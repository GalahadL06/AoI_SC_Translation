#!/usr/bin/env python3
"""
Civilopedia 按 #XXX_ 标记分块。

用法:
    python3 extract_blocks.py <input_file> [output_dir] [--preview]
    python3 extract_blocks.py <input_file> --at <block_idx> [--output <path>]

输出:
    <output_dir>/block_<NNNN>_<KEY>.txt    单块
    <output_dir>/blocks_index.json          索引
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gbk_codec import decode_1252_file


# 块标记正则:# 开头,后接 PRTO_/BLDG_/GCON_/TECH_/TERR_/GOVT_/RACE_/GOOD_/RULE_/ERAS_/DIFF_/ESPN_/EXPR_/CULT_/LEAD_/DESC_/GAME_
BLOCK_RE = re.compile(
    r'^#(PRTO|BLDG|GCON|TECH|TERR|GOVT|RACE|GOOD|RULE|ERAS|DIFF|ESPN|EXPR|CULT|LEAD|DESC_|GAME_)[A-Za-z0-9_ ]+'
)


def split_blocks(lines: list) -> list:
    """按 #块标记 分块。返回 [(start_idx, key, block_lines), ...]"""
    blocks = []
    current_start = None
    current_key = None
    current_lines = []

    for i, line in enumerate(lines):
        stripped = line.lstrip().rstrip('\r\n')
        m = BLOCK_RE.match(stripped)
        if m:
            # 新块开始
            if current_lines:
                blocks.append((current_start, current_key, current_lines))
            # 提取 KEY(去掉换行)
            key_match = re.match(r'^(#[A-Za-z0-9_ ]+?) *$', stripped)
            current_key = key_match.group(1) if key_match else stripped.split()[0]
            current_start = i
            current_lines = [line]
        else:
            if current_key is None:
                # 文件开头在第一个块标记前的内容(注释、license 等),合并到第一个块
                if i < 50:
                    current_key = '__HEADER__'
                    current_start = i
            current_lines.append(line)

    if current_lines:
        blocks.append((current_start, current_key, current_lines))

    return blocks


def save_block(out_dir: str, idx: int, key: str, lines: list):
    """保存单个块到文件。"""
    safe_key = re.sub(r'[^A-Za-z0-9_]', '_', key)
    path = os.path.join(out_dir, f'block_{idx:04d}_{safe_key}.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', help='源 .txt 文件(WINDOWS-1252)')
    ap.add_argument('output_dir', nargs='?', default='tmp/blocks', help='输出目录')
    ap.add_argument('--preview', action='store_true', help='只打印不写文件')
    ap.add_argument('--at', type=int, help='抽取指定索引的块(0-based)')
    ap.add_argument('--output', help='与 --at 配合,指定输出路径')
    args = ap.parse_args()

    if not os.path.exists(args.input):
        print(f'Input not found: {args.input}', file=sys.stderr)
        sys.exit(1)

    lines = decode_1252_file(args.input)
    blocks = split_blocks(lines)
    print(f'Total blocks: {len(blocks)}', file=sys.stderr)

    if args.at is not None:
        if args.at < 0 or args.at >= len(blocks):
            print(f'Block index out of range: {args.at}', file=sys.stderr)
            sys.exit(1)
        start, key, blines = blocks[args.at]
        out_path = args.output or os.path.join(args.output_dir, f'block_{args.at:04d}.txt')
        os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
        with open(out_path, 'w', encoding='utf-8') as f:
            f.writelines(blines)
        print(f'Block {args.at} ({key}) lines {start}-{start+len(blines)-1} -> {out_path}', file=sys.stderr)
        return

    if args.preview:
        for i, (start, key, blines) in enumerate(blocks[:20]):
            print(f'[{i:04d}] {key}  lines {start}-{start+len(blines)-1}  ({len(blines)} lines)')
        if len(blocks) > 20:
            print(f'... and {len(blocks) - 20} more')
        return

    os.makedirs(args.output_dir, exist_ok=True)
    index = []
    for i, (start, key, blines) in enumerate(blocks):
        path = save_block(args.output_dir, i, key, blines)
        index.append({
            'idx': i,
            'key': key,
            'start_line': start,
            'end_line': start + len(blines) - 1,
            'line_count': len(blines),
            'path': path,
        })
    idx_path = os.path.join(args.output_dir, 'blocks_index.json')
    with open(idx_path, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    print(f'Wrote {len(blocks)} blocks + index to {args.output_dir}', file=sys.stderr)


if __name__ == '__main__':
    main()