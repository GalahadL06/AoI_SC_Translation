#!/usr/bin/env python3
"""
将翻译后的块写回到原文件。

用法:
    python3 reassemble.py <source_file> <translated_blocks_dir> [--in-place]

<translated_blocks_dir>/ 中应有 block_<NNNN>.txt 系列,文件名索引必须连续。
缺失的块视为未翻译,从源文件保留原文(仅 Phase 1 不该出现)。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gbk_codec import decode_1252_file, safe_write_gbk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', help='源文件(WINDOWS-1252)')
    ap.add_argument('blocks_dir', help='块目录')
    ap.add_argument('--in-place', action='store_true', help='写回源文件路径')
    ap.add_argument('--output', help='输出路径(默认覆盖源文件路径)')
    args = ap.parse_args()

    if not os.path.exists(args.source):
        print(f'Source not found: {args.source}', file=sys.stderr)
        sys.exit(1)

    if not os.path.isdir(args.blocks_dir):
        print(f'Blocks dir not found: {args.blocks_dir}', file=sys.stderr)
        sys.exit(1)

    # 加载块索引(若存在)
    idx_path = os.path.join(args.blocks_dir, 'blocks_index.json')
    if os.path.exists(idx_path):
        # blocks_index.json 是 UTF-8,块文件是 GBK
        with open(idx_path, 'r', encoding='utf-8') as f:
            index = json.load(f)
    else:
        # 用文件名排序作为索引
        files = sorted(f for f in os.listdir(args.blocks_dir) if f.startswith('block_') and f.endswith('.txt'))
        index = [{'idx': i, 'path': os.path.join(args.blocks_dir, f)} for i, f in enumerate(files)]

    # 读取源
    src_lines = decode_1252_file(args.source)

    # 读所有块(按 idx)
    block_text = {}
    for entry in index:
        path = entry['path']
        if not os.path.exists(path):
            print(f'Block missing: {path}', file=sys.stderr)
            sys.exit(1)
        # 先尝试 GBK,失败用 UTF-8
        with open(path, 'rb') as f:
            raw = f.read()
        try:
            content = raw.decode('gbk')
        except UnicodeDecodeError:
            content = raw.decode('utf-8', errors='replace')
        block_text[entry['idx']] = content

    # 重组(基于块索引的 start_line/end_line)
    # 但简单做法:把所有块按 idx 顺序拼起来,假设边界对齐
    new_lines = []
    for i, entry in enumerate(sorted(index, key=lambda e: e['idx'])):
        new_lines.append(block_text[entry['idx']])

    # 用 \r\n 连接(若原文件没用 \r\n,需要兼容)
    full = ''.join(new_lines)
    # 归一化行终止符
    full = full.replace('\r\n', '\n').replace('\r', '\n').replace('\n', '\r\n')

    target = args.output or args.source
    if args.in_place:
        target = args.source

    safe_write_gbk(target, full)
    print(f'Wrote: {target}')


if __name__ == '__main__':
    main()