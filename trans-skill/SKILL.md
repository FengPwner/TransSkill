---
name: trans-skill
description: 翻译纯文本、文档（PDF/DOCX/PPTX/XLSX/EPUB/MD/HTML）、开源项目语言文件（.po/.json/.yaml/.strings/.arb）、网页、字幕。用户说“翻译这个文件”“把这个文档翻成英文”“本地化这个项目”“translate this repo”时使用。用户只是问翻译工具推荐或要求解释外语词含义时，不要使用。
license: MIT
---

# TransSkill

## 第一步：判断类型

| 类型 | 特征 | 路径 |
|---|---|---|
| 纯文本 | 粘贴的一段话，无文件路径 | 直接翻译，只输出译文 |
| 文档 | .pdf/.docx/.pptx/.xlsx/.epub/.md/.html | 调用 tlate |
| 项目字符串 | 含 .po/.json/.yaml/.strings/.arb 的目录 | 调用 kaeris |
| 字幕 | .srt/.vtt | 按纯文本规则，保留时间轴 |

## 第二步：检测工具

运行 `python3 scripts/check_tools.py`。

### tlate 可用

```bash
tlate init <源文件> --from auto --to <目标语言>
tlate extract <源文件> --result $RESULT
# 翻译 $RESULT/work/segments.jsonl 的 text 字段
# 译文写入 $RESULT/work/translations/*.jsonl
tlate apply --result $RESULT
tlate qa <源文件> $RESULT/output/<译文文件> --result $RESULT
```

目录模式加 `--profile web`。tlate 不覆盖源文件。

### tlate 不可用

告知用户安装：`pip install tlate`（Python ≥ 3.12）。不要自己解析二进制格式。

### kaeris 可用

```bash
kaeris translate locales/en.json --langs es,fr,ja --out locales
```

增量加 `--only-new`，保留品牌名加 `--keep "GitHub,OpenAI"`。

### kaeris 不可用

告知用户安装：`pip install kaeris`。

## 第三步：纯文本/字幕

1. 未指定源语言则自动检测。
2. 目标语言未指定时：中文→英文，其他→中文。
3. 保持段落结构、标点风格、语气。
4. 只输出译文，不加引导语。
5. 字幕保留时间轴、序号、格式标记。

## 通用禁令

- 不翻译代码、命令、URL、文件路径、变量名。
- 不覆盖源文件，输出写入新目录。
- 占位符（`{...}`、`%s`、`%1$s`、`%d`）翻译前后数量必须一致。
- 工具不可用时不要硬翻二进制文件，告知用户安装。
- 输入为空或无法识别语言时，回复“请提供需要翻译的内容”。