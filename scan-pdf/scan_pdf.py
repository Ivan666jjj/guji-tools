#!/usr/bin/env python3
"""
古籍 PDF 扫描工具
古籍 PDF Scanner — Scans PDFs using OCR
Supports traditional Chinese, vertical text, rare characters.
Cross-platform: Windows / macOS / Linux
"""

import sys
import os
import json
import argparse
from pathlib import Path

from rapidocr_onnxruntime import RapidOCR
import fitz  # PyMuPDF


def pdf_to_images(pdf_path: str, dpi: int = 300) -> list:
    """
    Convert PDF pages to PIL Images using PyMuPDF.
    Higher DPI = better OCR quality for scanned docs.
    """
    doc = fitz.open(pdf_path)
    images = []
    for page_num in range(len(doc)):
        page = doc[page_num]
        # Render page to pixmap at specified DPI
        zoom = dpi / 72  # PDF default is 72 DPI
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        # Convert to PIL Image
        from PIL import Image
        import io
        img_data = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_data))
        images.append((page_num + 1, img))
    doc.close()
    return images


def ocr_image(ocr_engine: RapidOCR, image, page_num: int):
    """
    Run OCR on a single image and return structured results.
    """
    result, elapse = ocr_engine(image)
    
    if result is None:
        return {
            "page": page_num,
            "text": "",
            "blocks": [],
            "elapse": sum(elapse) if elapse else 0
        }
    
    blocks = []
    full_text_lines = []
    
    # result format: list of [bbox, text, confidence]
    for line in result:
        bbox = line[0]
        text = line[1]
        confidence = line[2] if len(line) > 2 else 0.0
        
        blocks.append({
            "text": text,
            "confidence": round(float(confidence), 4),
            "bbox": [[float(p[0]), float(p[1])] for p in bbox]
        })
        full_text_lines.append(text)
    
    return {
        "page": page_num,
        "text": "\n".join(full_text_lines),
        "blocks": blocks,
        "elapse": round(sum(elapse), 2) if elapse else 0
    }


def scan_pdf(pdf_path: str, dpi: int = 300, page_limit: int = 0,
             output_format: str = "text", verbose: bool = False):
    """
    Scan a PDF (text or image-based) and extract Chinese text.
    
    Args:
        pdf_path: Path to the PDF file
        dpi: Resolution for rendering (higher = better OCR for scanned docs)
        page_limit: Max pages to process (0 = all)
        output_format: "text", "json", or "markdown"
        verbose: Print progress to stderr
    """
    if not os.path.exists(pdf_path):
        return {"error": f"File not found: {pdf_path}"}
    
    pdf_path = str(pdf_path)
    
    if verbose:
        print(f"📄 Opening PDF: {pdf_path}", file=sys.stderr)
    
    # Initialize OCR engine
    ocr_engine = RapidOCR()
    
    if verbose:
        print(f"🖼️  Converting PDF to images at {dpi} DPI...", file=sys.stderr)
    
    # Convert PDF to images
    page_images = pdf_to_images(pdf_path, dpi=dpi)
    
    if page_limit > 0:
        page_images = page_images[:page_limit]
    
    if verbose:
        print(f"🔍 Running OCR on {len(page_images)} page(s)...", file=sys.stderr)
    
    # Process each page
    results = []
    for page_num, img in page_images:
        if verbose:
            print(f"   Page {page_num}/{len(page_images)}...", file=sys.stderr)
        page_result = ocr_image(ocr_engine, img, page_num)
        results.append(page_result)
    
    # Build output
    metadata = {
        "source": pdf_path,
        "pages_processed": len(results),
        "total_pages": len(page_images),
        "dpi": dpi
    }
    
    if output_format == "json":
        return {
            "metadata": metadata,
            "pages": results
        }
    elif output_format == "markdown":
        lines = []
        lines.append(f"# 古籍扫描结果 — {os.path.basename(pdf_path)}\n")
        for p in results:
            lines.append(f"## 第 {p['page']} 页\n")
            lines.append(p["text"])
            lines.append("")
        return {"metadata": metadata, "markdown": "\n".join(lines), "text": "\n".join(p["text"] for p in results)}
    else:  # text
        full_text = ""
        for p in results:
            full_text += f"--- 第 {p['page']} 页 ---\n{p['text']}\n\n"
        return {"metadata": metadata, "text": full_text}


def main():
    parser = argparse.ArgumentParser(description="📜 古籍 PDF 扫描工具")
    parser.add_argument("pdf_path", help="PDF 文件路径")
    parser.add_argument("--dpi", type=int, default=300, help="渲染 DPI（默认 300，越高 OCR 越准）")
    parser.add_argument("--pages", type=int, default=0, help="处理页数限制（0=全部）")
    parser.add_argument("--format", choices=["text", "json", "markdown"], default="text",
                       help="输出格式（默认 text）")
    parser.add_argument("--output", "-o", help="输出文件路径（可选）")
    parser.add_argument("--verbose", "-v", action="store_true", help="显示详细进度")
    
    args = parser.parse_args()
    
    result = scan_pdf(
        pdf_path=args.pdf_path,
        dpi=args.dpi,
        page_limit=args.pages,
        output_format=args.format,
        verbose=args.verbose
    )
    
    if "error" in result:
        print(f"❌ {result['error']}", file=sys.stderr)
        sys.exit(1)
    
    if args.format == "json":
        output = json.dumps(result, ensure_ascii=False, indent=2)
    elif args.format == "markdown":
        output = result["markdown"]
    else:
        output = result["text"]
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        if args.verbose:
            print(f"✅ 已保存到: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
