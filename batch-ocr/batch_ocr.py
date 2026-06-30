#!/usr/bin/env python3
"""
批量 OCR — 扫描整个文件夹的 PDF/图片文件
Batch OCR — Scan all PDFs/images in a folder
Cross-platform: Windows / macOS / Linux
"""

import sys
import os
import argparse
from pathlib import Path

# 添加 scan-pdf 目录到导入路径
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
sys.path.insert(0, str(PROJECT_DIR / 'scan-pdf'))


def main():
    parser = argparse.ArgumentParser(description="📚 批量 OCR 处理器")
    parser.add_argument("input_dir", help="输入文件夹路径（包含 PDF/图片）")
    parser.add_argument("--output", "-o", default="./output", help="输出文件夹（默认为 ./output）")
    parser.add_argument("--dpi", type=int, default=300, help="渲染 DPI")
    parser.add_argument("--format", choices=["text", "json", "markdown"], default="text")
    parser.add_argument("--ext", default=".pdf,.png,.jpg,.jpeg,.tiff",
                       help="扫描的文件扩展名（逗号分隔，默认 .pdf,.png,.jpg,.jpeg,.tiff）")
    parser.add_argument("--verbose", "-v", action="store_true")

    args = parser.parse_args()
    
    input_path = Path(args.input_dir)
    if not input_path.is_dir():
        print(f"❌ 输入路径不存在或不是文件夹: {args.input_dir}", file=sys.stderr)
        sys.exit(1)
    
    # 收集所有匹配扩展名的文件
    exts = [e.strip().lower() for e in args.ext.split(",")]
    files = []
    for ext in exts:
        files.extend(input_path.rglob(f"*{ext}"))
    
    files = sorted(set(files))
    
    if not files:
        print(f"❌ 在 {args.input_dir} 中未找到 {exts} 文件", file=sys.stderr)
        sys.exit(1)
    
    # Create output dir
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"📂 找到 {len(files)} 个文件，开始批量处理...")
    
    from scan_pdf import scan_pdf
    
    success = 0
    fail = 0
    for f in files:
        try:
            if args.verbose:
                print(f"  🔍 处理: {f.name}...")
            ext = args.format
            result = scan_pdf(str(f), dpi=args.dpi, output_format=ext, verbose=args.verbose)
            if "error" in result:
                print(f"  ❌ {f.name}: {result['error']}", file=sys.stderr)
                fail += 1
                continue
            out_path = output_dir / f"{f.stem}_ocr.{ext if ext != 'markdown' else 'md'}"
            with open(out_path, "w", encoding="utf-8") as out:
                if ext == "json":
                    import json
                    out.write(json.dumps(result, ensure_ascii=False, indent=2))
                elif ext == "markdown":
                    out.write(result["markdown"])
                else:
                    out.write(result["text"])
            success += 1
        except Exception as e:
            print(f"  ❌ {f.name}: {e}", file=sys.stderr)
            fail += 1
    
    print(f"\n✅ 完成: 成功 {success}, 失败 {fail}")

if __name__ == "__main__":
    main()
