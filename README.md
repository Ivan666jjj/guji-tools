<p align="center">
  <h1 align="center">📜 古籍工具集 Guji Tools</h1>
  <p align="center">
    给古籍爱好者的 PDF 文字提取工具 · 纯 Python 实现
    <br>
    Windows / macOS / Linux 都能用
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.8%2B-blue" alt="Python">
    <img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-green" alt="Platform">
    <img src="https://img.shields.io/badge/许可证-MIT-orange" alt="License">
  </p>
</p>

---

## 🤔 这是做什么的？

把古籍扫描版 PDF（繁体字、竖排、生僻字）里的文字**自动识别**出来，变成可以复制、搜索、编辑的文字。

**举个实际用法：**
> 你手头有一本《说文解字》的扫描版 PDF（全是图片，文字不能复制），
> 用这个工具扫一下，就能把里面的文字全部提取出来。

---

## 🪜 小白一步一步安装指南

### 第一步：确认有没有 Python

打开终端（Windows 叫"命令提示符"或 PowerShell，Mac 叫"终端"），输入：

```bash
python3 --version
```

- 如果显示 `Python 3.8` 或更高版本 → ✅ 可以继续
- 如果提示"找不到命令" → 去 https://python.org 下载安装（安装时勾选"Add Python to PATH"）

### 第二步：下载本工具

有两个方法：

<details>
<summary><b>方法 A：下载 ZIP 包（推荐小白）</b></summary>

1. 打开 https://github.com/Ivan666jjj/guji-tools
2. 点绿色的 **Code** 按钮 → **Download ZIP**
3. 解压到任意文件夹（比如桌面上的 `guji-tools` 文件夹）
4. 打开终端，进入那个文件夹：
   ```bash
   cd ~/Desktop/guji-tools
   ```
</details>

<details>
<summary><b>方法 B：用 git 下载（推荐有编程经验的人）</b></summary>

```bash
git clone https://github.com/Ivan666jjj/guji-tools.git
cd guji-tools
```
</details>

### 第三步：安装依赖

在终端（已经进入 `guji-tools` 文件夹的状态下）执行：

```bash
pip3 install -r scan-pdf/requirements.txt
```

这一步会安装需要用到的 Python 工具包。如果报错，可以试试：

```bash
pip3 install rapidocr-onnxruntime PyMuPDF Pillow
```

### 第四步：开始扫描！

```bash
python3 scan-pdf/scan_pdf.py 你的古籍文件.pdf --format text --verbose
```

把 `你的古籍文件.pdf` 替换成你实际的 PDF 文件路径。

**小提示：**
- 可以把 PDF 拖到终端窗口里，它会自动填入文件路径
- `--verbose` 会显示扫描进度
- `--format text` 输出纯文字，`--format markdown` 输出 Markdown 格式

### 第五步：把结果保存到文件

```bash
python3 scan-pdf/scan_pdf.py 古籍.pdf --format markdown --output 结果.md
```

这样就会生成一个 `结果.md` 文件，可以用记事本或 Markdown 阅读器打开。

---

## 🎯 常见问题

<details>
<summary><b>Q: 识别出来的文字有错误怎么办？</b></summary>
OCR 识别不可能 100% 准确，尤其是古籍的繁体字和生僻字。可以试试提高识别精度：

```bash
python3 scan-pdf/scan_pdf.py 古籍.pdf --dpi 400 --verbose
```

`--dpi` 数字越大识别越准，但也会更慢。一般 300-400 就够用了。
</details>

<details>
<summary><b>Q: 提示 "Python 找不到" 怎么办？</b></summary>
说明你没装 Python，或者装了但终端找不到。去 https://python.org 下载安装，安装时**务必勾选 "Add Python to PATH"**。
</details>

<details>
<summary><b>Q: 扫描速度慢吗？</b></summary>
一页大概 1-2 秒。一本 100 页的古籍大约 2-3 分钟扫完。
</details>

<details>
<summary><b>Q: 可以批量扫很多本吗？</b></summary>
可以。把 PDF 都放在一个文件夹里，然后：

```bash
python3 batch-ocr/batch_ocr.py ./你的文件夹 -o ./输出文件夹
```
</details>

<details>
<summary><b>Q: 可以分析文言文的字频吗？</b></summary>
可以。先把古籍扫成文字，然后用字频工具分析：

```bash
python3 text-stats/text_stats.py 提取的文字.txt
```

会输出：总字数、用了多少个不同的字、最常用的 50 个字、高频词组等。
</details>

---

## 📖 其他工具快速索引

| 如果你想…… | 看这个教程 |
|------------|-----------|
| 用 AI 帮读古籍 PDF | `guides/ancient-pdf-reader.md` |
| 对比两个古籍版本的差异 | `guides/compare-texts.md` |
| 繁体转简体 / 竖排转横排 | `guides/convert-text.md` |
| 自动生成论文大纲 | `guides/paper-outline.md` |
| PDF 转读书笔记 | `guides/pdf-to-notes.md` |

---

## 📄 许可证

MIT © 2026 严小焕 · 中国人民大学文学院强基古文字方向

如有问题或建议，欢迎联系：**1416578309@qq.com**

---

*有问题可以来 GitHub 提 Issue，我会看到。*
