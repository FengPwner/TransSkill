# 开源项目/应用字符串本地化规则

使用 kaeris 处理应用字符串文件。支持 JSON、YAML、.strings、.po、ARB、Android XML。

## 占位符保护
- `{name}`、`{count}` 原样保留。
- `%s`、`%d`、`%1$s` 原样保留，顺序不可随意调换。
- ICU MessageFormat 的 plural/select 结构不可破坏。
- 不把占位符翻译成目标语言词汇。

## 增量翻译
```bash
kaeris translate locales/en.json --langs es,fr,ja --out locales --only-new
```

## 品牌名
```bash
kaeris translate locales/en.json --langs de --keep "GitHub,OpenAI"
```

## 上下文提示
```bash
kaeris translate locales/en.json --langs de,ja --context "a mobile banking app for teenagers"
```

## 输出与校验
默认输出在源文件旁或 --out 指定目录，按语言命名（es.json、ja.json）。翻译后用 scripts/validate_placeholders.py 对比占位符数量，不一致则报错不写入。