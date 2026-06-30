# 古籍工具集 Guji Tools

汉语言文学 / 古籍爱好者专用工具包。无需 AI 框架，直接命令行运行。

## 包含工具

| 工具 | 说明 | 类型 |
|------|------|:----:|
| `scan-pdf` | 古籍 PDF 扫描 OCR — 繁体/竖排/生僻字识别 | ✅ 可执行脚本 |
| `ancient-pdf-reader` | 古籍 PDF 阅读器使用指南 | 📖 教程 |
| `batch-ocr` | 批量扫描文件夹 PDF/图片 | ✅ 可执行脚本 |
| `compare-texts` | 文献版本对读/校勘方法 | 📖 教程 |
| `convert-text` | 繁简转换/竖排转横排/文言断句方法 | 📖 教程 |
| `paper-outline` | 论文大纲自动生成方法 | 📖 教程 |
| `pdf-to-notes` | PDF → 读书笔记方法 | 📖 教程 |
| `text-stats` | 古典文献字频/词频分析 | ✅ 可执行脚本 |

## 快速开始

```bash
# 安装扫描工具
pip install -r scan-pdf/requirements.txt

# 扫描一本古籍 PDF
python scan-pdf/scan_pdf.py 古籍.pdf --format text --verbose
```

## 许可证

MIT
