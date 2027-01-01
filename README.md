# TransSkill

一个面向 AI Agent 的翻译技能（Agent Skill），覆盖纯文本、文档、开源项目语言文件和字幕。纯文本由模型直接翻译；文档和项目字符串委托给确定性 CLI 处理，避免模型直接改写二进制格式导致结构损坏。

## 能力范围

| 类型 | 支持格式 | 处理方式 |
|---|---|---|
| 纯文本 | 任意粘贴文本 | 模型直接翻译 |
| 文档 | PDF、DOCX、PPTX、XLSX、EPUB、Markdown、HTML | `tlate` CLI |
| 项目字符串 | JSON、YAML、.strings、.po、ARB、Android XML | `kaeris` CLI |
| 字幕 | SRT、VTT | 按纯文本规则，保留时间轴 |

## 目录结构

```text
trans-skill/
├── SKILL.md                      # 路由规则与通用禁令
├── references/
│   ├── document-formats.md       # 各文档格式注意事项
│   └── localization-rules.md     # 语言文件本地化规则
├── scripts/
│   ├── check_tools.py            # 检测 tlate / kaeris 是否可用
│   └── validate_placeholders.py  # 校验占位符数量一致
└── assets/
    └── glossary-template.md      # 术语表模板
```

## 安装

1. 克隆或复制 `trans-skill/` 到 Agent 的技能目录：

```bash
# Claude Code 个人技能
cp -r trans-skill ~/.claude/skills/
```

目录名必须与 `SKILL.md` 中 `name` 字段一致（`trans-skill`）。

2. 按需安装外部工具：

```bash
pip install tlate    # 文档翻译，Python ≥ 3.12
pip install kaeris   # 应用字符串本地化
```

3. 重启客户端。

## 使用

### 纯文本

直接说：

```text
翻译成英文：今天天气很好
```

Agent 自动触发 TransSkill，只输出译文。

### 文档

```text
把这个文档翻译成英文：/path/to/report.docx
```

Agent 会先运行 `scripts/check_tools.py`。`tlate` 可用时走提取→翻译→写回→QA 流程；不可用时提示安装，不会硬翻二进制文件。

### 开源项目字符串

```text
把 locales/en.json 本地化成西班牙语和日语
```

Agent 调用 `kaeris translate`，默认占位符安全。增量翻译加 `--only-new`，保留品牌名加 `--keep`。

### 字幕

```text
把 subtitles.srt 翻成中文
```

保留时间轴和序号，只翻译文本行。

## 设计原则

- **路由而非硬翻**：`SKILL.md` 只判断类型、检测工具、下发规则；格式解析和重建交给 `tlate` / `kaeris`。
- **不覆盖源文件**：所有输出写入新目录或新文件。
- **占位符安全**：`{name}`、`%s`、`%1$s`、ICU plural 结构在翻译前后数量必须一致，由 `validate_placeholders.py` 校验。
- **不翻译代码**：代码、命令、URL、文件路径、变量名原样保留。
- **排除条件**：问翻译工具推荐或解释外语词含义时不触发本技能。

## 测试清单

1. **纯文本**：`翻译成英文：今天天气很好` → 只输出译文。
2. **文档**：给一个 `.docx` 路径 → 调用 `tlate`，而非直接输出英文段落。
3. **占位符**：给含 `{count}` 和 `%s` 的 JSON 片段 → 占位符数量一致。
4. **排除**：问“翻译软件哪个好用” → 不触发 TransSkill。

## 常见问题

**Q：没装 tlate / kaeris 能用吗？**
纯文本和字幕可以。文档和项目字符串会提示安装对应工具，不会用模型能力硬翻。

**Q：翻译会覆盖原文件吗？**
不会。`tlate` 输出到 `tlate-output/` 下带时间戳的目录；`kaeris` 输出到 `--out` 指定目录或源文件旁的新语言文件。

**Q：占位符被翻译坏了怎么办？**
翻译后用 `validate_placeholders.py` 校验，数量或集合不一致会报错，不写入。

**Q：怎么保证同一项目术语一致？**
填写 `assets/glossary-template.md`，通过 `tlate --glossary` 传入；`kaeris` 用 `--keep` 保留品牌名。

## 许可

MIT