@echo off
REM 古籍工具集 — 一键安装脚本 (Windows)
REM Guji Tools — One-click setup (Windows)

echo 📦 古籍工具集 — 安装中...
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 需要 Python 3.8+，请先安装: https://python.org
    pause
    exit /b 1
)

echo ✅ Python: 
python --version

echo.
echo 📥 安装核心依赖...
python -m pip install --upgrade pip -q
python -m pip install -r scan-pdf\requirements.txt

echo.
echo ✅ 安装完成！
echo.
echo 📖 使用方法：
echo   # 扫描一本古籍 PDF
echo   python scan-pdf\scan_pdf.py 古籍.pdf --format text --verbose
echo.
echo   # 批量扫描整个文件夹
echo   python batch-ocr\batch_ocr.py .\古籍文件夹 -o .\output
echo.
echo   # 字频词频分析
echo   python text-stats\text_stats.py 文本.txt -v
echo.
echo 📖 更多教程见 guides\ 目录

pause
