<p align="center">
  <h1 align="center">📜 古籍工具集 Guji Tools</h1>
  <p align="center">
    汉语言文学 / 古籍爱好者专用命令行工具包
    <br>
    无需 AI 框架，纯 Python 实现，跨平台可用
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.8%2B-blue" alt="Python">
    <img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-green" alt="Platform">
    <img src="https://img.shields.io/badge/许可证-MIT-orange" alt="License">
    <img src="https://img.shields.io/badge/古籍爱好者-适用-brightgreen" alt="Guji">
  </p>
</p>

---

## 📦 包含工具

| 工具 | 说明 | 类型 |
|------|------|:----:|
| `scan-pdf` | 古籍 PDF 扫描 OCR — 繁体/竖排/生僻字识别 | ✅ 可执行脚本 |
| `batch-ocr` | 批量扫描文件夹内所有 PDF/图片 | ✅ 可执行脚本 |
| `text-stats` | 古典文献字频/词频/句式量化分析 | ✅ 可执行脚本 |
| `ancient-pdf-reader` | 古籍 PDF 阅读器使用指南 | 📖 教程 |
| `compare-texts` | 文献版本对读/校勘方法 | 📖 教程 |
| `convert-text` | 繁简转换/竖排转横排/文言断句方法 | 📖 教程 |
| `paper-outline` | 论文大纲自动生成方法 | 📖 教程 |
| `pdf-to-notes` | PDF → 读书笔记方法 | 📖 教程 |

## 🚀 一分钟上手

```bash
# 1. 安装依赖
pip install -r scan-pdf/requirements.txt

# 2. 扫描一本古籍 PDF
python scan-pdf/scan_pdf.py 古籍.pdf --format text --verbose

# 3. 导出为 Markdown
python scan-pdf/scan_pdf.py 古籍.pdf --format markdown --output 结果.md
```

## 📥 安装方式

### macOS / Linux

```bash
git clone https://github.com/Ivan666jjj/guji-tools.git
cd guji-tools
bash install.sh
```

### Windows

```bash
git clone https://github.com/Ivan666jjj/guji-tools.git
cd guji-tools
双击 install.bat
```

## 🔧 工具详解

### 1. 古籍 PDF 扫描（scan-pdf）

支持繁简中文、竖排文字、生僻字的 OCR 识别。基于 RapidOCR（PP-OCRv4）引擎。

```bash
python scan-pdf/scan_pdf.py 古籍.pdf \
  --format markdown \     # 输出格式：text / json / markdown
  --dpi 400 \             # DPI 越高识别越准（默认 300）
  --pages 10 \            # 只扫前 10 页（默认全部）
  --verbose               # 显示进度
```

### 2. 批量 OCR（batch-ocr）

```bash
python batch-ocr/batch_ocr.py ./古籍文件夹 -o ./输出文件夹 --verbose
```

### 3. 文本统计分析（text-stats）

```bash
python text-stats/text_stats.py 文本.txt -v
```

输出包含：总字数、不重复字数、Top 50 字频、高频双字词、句子数、平均句长。

### 4. 指南类工具（guides/）

| 教程 | 用途 |
|------|------|
| `ancient-pdf-reader.md` | 古籍 PDF 阅读与提取 |
| `compare-texts.md` | 版本对读、校勘比对 |
| `convert-text.md` | 繁简转换、竖排转横排 |
| `paper-outline.md` | 论文大纲生成 |
| `pdf-to-notes.md` | 读书笔记 / 文献综述 |

## 🧪 适用场景

- 📖 古籍爱好者快速提取扫描版 PDF 文字
- 📚 汉语言文学专业学生做文献整理
- 🔍 校勘、版本比对
- 📊 古典文献字频/词频量化研究
- 📝 论文写作辅助

## 📄 许可证

MIT © 2026 Ivan666jjj
