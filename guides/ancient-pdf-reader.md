# 古籍 PDF 阅读器使用指南

适用于：文字版 PDF / 扫描版 PDF / 繁体竖排古籍

## 方法一：使用 OCR 工具（推荐）

```bash
python scan-pdf/scan_pdf.py 古籍.pdf --format text --verbose
```

## 方法二：使用 AI 工具

如果只是想快速阅读某本书，可以把 PDF 发给 ChatGPT / Claude / DeepSeek 等 AI 工具，它们可以直接读取 PDF 内容。

建议提示词：
> 这是一本古籍 PDF，请帮我提取文字内容，注意繁体字和竖排格式。

## 常见问题

**Q: OCR 识别效果不好怎么办？**
A: 试试提高 DPI：`--dpi 400`，或者确保 PDF 清晰度足够。

**Q: 输出的文字是横排的？**
A: 目前 OCR 输出是按识别顺序排列的。古籍原书是竖排的，但输出的文字会自动按左到右、上到下的顺序排列。
