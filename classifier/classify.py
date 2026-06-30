#!/usr/bin/env python3
"""
小焕归类器 — 自动整理文件和资料
Classify your files into organized folders by content type.
Cross-platform: Windows / macOS / Linux

用法：
  python classify.py ~/Desktop/我的资料        # 整理指定文件夹
  python classify.py ~/Desktop --dry-run       # 预览（不实际移动）
  python classify.py --help                    # 查看所有选项
"""

import os
import sys
import re
import shutil
import argparse
from pathlib import Path
from datetime import datetime


# ===== 分类规则 =====
# 格式：(关键词列表, 目标文件夹名)
RULES = [
    # 音韵学与文字学
    (['音韵','上古音','说文','古音','声母','韵母','王力','諧聲','谐声','文字学',
      '三十韵','韵部','韻部','广韵','切韵','聲類','声类','等韵','反切','中古音'], '音韵学与文字学'),
    # 古代汉语
    (['古代汉语','文言','语法通论','通论','句读','被动句','宾语前置','判断句','介词短语',
      '使动用法','意动用法','词类活用'], '古代汉语'),
    # 现代汉语
    (['现代汉语','普通话','语义','修辞','模拟题','复习大纲','期末','期中','词汇','语法'], '现代汉语'),
    # 先秦文学
    (['诗经','楚辞','庄子','孟子','荀子','韩非','墨子','老子','论语','左传','战国策',
      '国殇','桃夭','七月','氓','关雎','蒹葭','先秦','诸子','尚书','周易','礼记'], '先秦文学'),
    # 法学
    (['民法','刑法','诉讼法','宪法','行政法','国际法','经济法','法理','法制史','权利',
      '义务','合同','侵权','物权','债权','法学','法律'], '法学'),
    # 英语
    (['english','ielts','toefl','cet4','cet6','单词','英语','外语','grammar',
      'vocabulary','reading','writing','listening'], '英语'),
    # 传统文化
    (['术数','八字','风水','易经','周易','中医','养生','命理','星象','紫微',
      '五行','八卦','六爻','奇门','太乙'], '传统文化'),
    # 办公软件
    (['excel','word','ppt','powerpoint','wps','办公','office','实操','教程',
      '电子表格','文档','演示'], '办公软件'),
    # 旅游规划
    (['旅游','旅行','攻略','景点','酒店','机票','行程','签证','地图','民宿',
      '高铁','航班','自由行'], '旅游规划'),
    # 图片素材
    (['png','jpg','jpeg','gif','webp','bmp','svg','heic'], '图片素材', by_ext=True),
    # 影视
    (['电影','影视','剧集','综艺','纪录片','动漫','片单','追剧','影评','字幕','剪辑'], '影视'),
    # 工具书
    (['字典','词典','手册','工具书','康熙','辞海','辞源','辞典','词典','全书'], '工具书'),
    # 读书报告与论文
    (['读书报告','读书笔记','论文','报告','札记','文献综述','读后感','书评'], '读书报告与论文'),
]


def classify_filename(filename: str) -> str:
    """根据文件名判断应该归到哪个分类。返回分类名，找不到返回 '其他'。"""
    name_lower = filename.lower()
    ext = Path(filename).suffix.lower().lstrip('.')
    name_no_ext = Path(filename).stem.lower()

    for keywords, category, *flags in RULES:
        by_ext = any(f == 'by_ext' for f in flags)
        if by_ext:
            # 按扩展名匹配
            if ext in keywords:
                return category
        else:
            # 按关键词匹配
            for kw in keywords:
                if kw in name_no_ext or kw in name_lower:
                    return category
    return '其他'


def classify_folder(input_dir: str, dry_run: bool = False, verbose: bool = False):
    """
    整理指定文件夹中的所有文件。
    
    Args:
        input_dir: 要整理的文件夹路径
        dry_run: 如果为 True，只预览不实际移动
        verbose: 显示详细信息
    """
    input_path = Path(input_dir)
    if not input_path.is_dir():
        print(f"❌ 文件夹不存在: {input_dir}", file=sys.stderr)
        sys.exit(1)

    # 扫描文件
    files = []
    for f in input_path.iterdir():
        if f.is_file() and f.name not in ('.DS_Store', 'Thumbs.db'):
            files.append(f)

    if not files:
        print("📂 文件夹是空的，没有需要整理的文件。")
        return

    # 遍历并分类
    classified = {}
    for f in files:
        category = classify_filename(f.name)
        if category not in classified:
            classified[category] = []
        classified[category].append(f)

    # 输出结果
    total = 0
    print(f"\n{'='*50}")
    print(f"  小焕归类器 — 整理报告")
    print(f"  文件夹: {input_dir}")
    if dry_run:
        print(f"  模式: 🔍 预览模式（不会移动文件）")
    print(f"{'='*50}\n")

    for category, cat_files in sorted(classified.items()):
        if category == '其他':
            continue
        print(f"  📁 {category}")
        for f in cat_files:
            dest_dir = input_path / category
            dest_path = dest_dir / f.name
            if not dry_run:
                dest_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(str(f), str(dest_path))
            if verbose:
                print(f"       {f.name}")
        cnt = len(cat_files)
        total += cnt
        print(f"     → {cnt} 个文件\n")

    # 处理"其他"
    if '其他' in classified:
        other_files = classified['其他']
        print(f"  📁 其他（未匹配到分类）")
        for f in other_files:
            dest_dir = input_path / '其他'
            dest_path = dest_dir / f.name
            if not dry_run:
                dest_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(str(f), str(dest_path))
            if verbose:
                print(f"       {f.name}")
        print(f"     → {len(other_files)} 个文件\n")
        total += len(other_files)

    print(f"{'='*50}")
    print(f"  ✅ 共整理 {total} 个文件")
    if dry_run:
        print(f"  （预览模式，未实际移动）")
    print(f"{'='*50}\n")

    # 写入日志
    if not dry_run:
        log_path = input_path / '归类日志.txt'
        with open(log_path, 'a', encoding='utf-8') as log:
            log.write(f"小焕归类器 — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            log.write(f"共整理 {total} 个文件\n")
            for category, cat_files in sorted(classified.items()):
                log.write(f"  {category}: {len(cat_files)} 个\n")
            log.write("\n")


def main():
    parser = argparse.ArgumentParser(
        description='📂 小焕归类器 — 自动整理文件和资料',
        epilog='示例: python classify.py ~/Desktop/我的资料 --dry-run'
    )
    parser.add_argument('folder', help='要整理的文件夹路径')
    parser.add_argument('--dry-run', '-n', action='store_true',
                       help='预览模式：只显示会怎么归类，不实际移动文件')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='显示每个文件的归类明细')

    args = parser.parse_args()
    classify_folder(args.folder, dry_run=args.dry_run, verbose=args.verbose)


if __name__ == '__main__':
    main()
