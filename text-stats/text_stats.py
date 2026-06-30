#!/usr/bin/env python3
"""
古典文献字频/词频/句式量化分析
Cross-platform: Windows / macOS / Linux
"""

import sys
import os
import json
import argparse
import re
from collections import Counter
from pathlib import Path


def analyze_text(text: str):
    """Analyze Chinese text: char frequency, word frequency, sentence stats."""
    # Clean text
    text = text.strip()
    
    # Sentence stats
    sentences = re.split(r'[。！？\n]', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # Char frequency (Chinese chars only)
    chars = [c for c in text if '\u4e00' <= c <= '\u9fff']
    char_freq = Counter(chars).most_common(50)
    
    # Bigram frequency (adjacent Chinese characters)
    bigrams = [chars[i] + chars[i+1] for i in range(len(chars)-1)]
    bigram_freq = Counter(bigrams).most_common(30)
    
    # Unique characters
    unique_chars = len(set(chars))
    
    return {
        "total_chars": len(chars),
        "unique_chars": unique_chars,
        "char_char_count_ratio": f"{unique_chars}/{len(chars)}",
        "top_50_chars": [{"char": c, "count": n, "freq": f"{n/len(chars)*100:.2f}%"} for c, n in char_freq],
        "top_30_bigrams": [{"bigram": b, "count": n} for b, n in bigram_freq],
        "total_sentences": len(sentences),
        "avg_sentence_length": round(len(chars) / max(len(sentences), 1), 1)
    }


def main():
    parser = argparse.ArgumentParser(description="📊 古典文献量化分析")
    parser.add_argument("input", help="输入文本文件路径")
    parser.add_argument("--output", "-o", help="输出 JSON 文件路径（可选）")
    parser.add_argument("--verbose", "-v", action="store_true")
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    if not input_path.is_file():
        print(f"❌ 文件不存在: {args.input}", file=sys.stderr)
        sys.exit(1)
    
    text = input_path.read_text(encoding="utf-8")
    
    if args.verbose:
        print(f"📖 已读取: {input_path.name} ({len(text)} 字符)", file=sys.stderr)
    
    result = analyze_text(text)
    
    output = json.dumps(result, ensure_ascii=False, indent=2)
    
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        if args.verbose:
            print(f"✅ 已保存到: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
