# 🧰 古籍工具集 · Guji Tools

面向古籍与汉语言文学材料的纯 Python 小工具集：扫描 PDF OCR、批量识别、按学科归类、字频统计。Windows / macOS / Linux 通用。

> 配套 AI 技能（说文、音韵、句读、格律等）：<https://github.com/Ivan666jjj/classical-chinese-skills>  
> 最近更新：2026-12-23

## 🧰 工具清单

| 工具 | 功能 | 入口 |
|---|---|---|
| `scan-pdf` | 古籍扫描 PDF 文字识别（繁体 / 竖排 / 生僻字） | `python scan-pdf/scan_pdf.py <pdf>` |
| `batch-ocr` | 文件夹批量 OCR | `python batch-ocr/batch_ocr.py <目录> -o <输出>` |
| `classifier` | 按学科 / 类型自动归类 PDF | `python classifier/classify.py <目录>` |
| `text-stats` | 文本字频、词频与句长统计 | `python text-stats/text_stats.py <文本>` |

## 🚀 安装

```bash
# macOS / Linux
bash install.sh

# 或手动安装依赖
python3 -m pip install -r scan-pdf/requirements.txt
```

依赖：Python 3.8+、`rapidocr-onnxruntime`、`PyMuPDF`、`Pillow`（见 `scan-pdf/requirements.txt`）。

## 📖 常用用法

```bash
# 扫描一本古籍 PDF
python scan-pdf/scan_pdf.py 古籍.pdf --format text --verbose

# 批量扫描整个文件夹
python batch-ocr/batch_ocr.py ./古籍文件夹 -o ./output

# 字频词频分析
python text-stats/text_stats.py 文本.txt -v
```

## 📚 使用指南

- [`guides/ancient-pdf-reader.md`](guides/ancient-pdf-reader.md)：古籍 PDF 阅读与 OCR 流程
- [`guides/pdf-to-notes.md`](guides/pdf-to-notes.md)：PDF → 读书笔记 / 札记
- [`guides/paper-outline.md`](guides/paper-outline.md)：论文框架生成提示词
- [`guides/compare-texts.md`](guides/compare-texts.md)：版本对读 / 校勘差异
- [`guides/convert-text.md`](guides/convert-text.md)：繁简、竖排与断句转换

## ✨ 特色

- **纯 Python**：无重依赖，跨平台
- **小白友好**：一键安装脚本（`install.sh` / `install.bat`）
- **针对古籍**：优先处理竖排、繁体、生僻字场景
