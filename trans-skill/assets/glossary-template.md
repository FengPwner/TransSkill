# 术语表

翻译前填写，供 tlate 的 --glossary 参数使用，保证同一文档/项目内术语译法一致。

| 源语言术语 | 目标语言译法 | 备注 |
|---|---|---|
| example term | 示例术语 | 可选说明 |
| API | API | 保留不译 |
| | | |
| | | |

## 使用方式

单文件：
```bash
tlate batch $RESULT/work/segments.jsonl --glossary $RESULT/glossary.md
```

项目模式：将本文件放在项目根目录，tlate init 会将其纳入工作区。