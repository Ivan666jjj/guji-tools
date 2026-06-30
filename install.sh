#!/usr/bin/env bash
# 古籍工具集 — 一键安装脚本 (macOS / Linux)
# Guji Tools — One-click setup (macOS / Linux)

set -e

echo "📦 古籍工具集 — 安装中..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 需要 Python 3.8+，请先安装: https://python.org"
    exit 1
fi

echo "✅ Python: $(python3 --version)"

# Install core dependencies
echo ""
echo "📥 安装核心依赖..."
python3 -m pip install --upgrade pip -q
python3 -m pip install -r scan-pdf/requirements.txt

echo ""
echo "✅ 安装完成！"
echo ""
echo "📖 使用方法："
echo "  # 扫描一本古籍 PDF"
echo "  python scan-pdf/scan_pdf.py 古籍.pdf --format text --verbose"
echo ""
echo "  # 批量扫描整个文件夹"
echo "  python batch-ocr/batch_ocr.py ./古籍文件夹 -o ./output"
echo ""
echo "  # 字频词频分析"
echo "  python text-stats/text_stats.py 文本.txt -v"
echo ""
echo "📖 更多教程见 guides/ 目录"
