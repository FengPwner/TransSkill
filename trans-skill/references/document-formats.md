# 文档格式翻译注意事项

所有文档翻译通过 tlate 执行。tlate 的 CLI 不调用 LLM API，翻译质量取决于 Agent 对 segments.jsonl 中文本的处理。

## Markdown / MDX
- 保留代码围栏内的内容不变。
- 保留表格结构、JSX/import 语句。
- tlate.toml 可选处理 YAML frontmatter。

## Office OOXML（.docx / .pptx / .xlsx）
- tlate 直接编辑 XML（w:lang、w:bidi），公式和 OLE 对象不动。
- 需要可选依赖：`pip install tlate[office]`。
- 不要手动解压 .docx 改 XML。

## PDF
- 文本型 PDF 自动提取。
- 扫描型 PDF：`tlate ocr <文件> --result <目录> --overlays`。
- 使用 pypdfium2 + 可插拔 OCR 引擎，不强制依赖 PyMuPDF。

## HTML / EPUB
- 保留 BOM/CRLF 和编码。
- EPUB 的 mimetype 不压缩，自动设置 dir="rtl"（如需要）。
- 拒绝 DRM 保护的 EPUB。

## 翻译 segments 时

每条记录含 id、text、protected。只翻译 text 中非 protected 的部分。译文写入 work/translations/ 下对应 JSONL，格式与 segments 一致，仅替换 text。