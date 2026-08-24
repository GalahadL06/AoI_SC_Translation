#!/usr/bin/env python3
"""
机械分行。30 字中点断行,优先按句末标点。

输入:已译文件(GB2312),按 #块 处理
输出:分行后文件(GB2312)
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gbk_codec import safe_write_gbk, decode_1252_file


BLOCK_RE = re.compile(r'^#(PRTO|BLDG|GCON|TECH|TERR|GOVT|RACE|GOOD|RULE|ERAS|DIFF|ESPN|EXPR|CULT|LEAD|DESC_|GAME_)[A-Za-z0-9_]+')

# 句末标点(优先拆分位置)
SENT_END_PUNCT = set('。！？.!?;；:：')
COMMA_PUNCT = set(',，')


def count_display_chars(s: str) -> int:
    """计算显示字符数($LINK<...> 只算显示名)。"""
    s2 = re.sub(r'\$LINK<[^>]*>', '', s)
    count = 0
    for ch in s2:
        if re.match(r'[一-鿿]', ch):
            count += 1
        elif re.match(r'[！-～]', ch):
            count += 1
        elif re.match(r'[A-Za-z0-9]', ch):
            count += 1
        else:
            count += 1
    return count


def find_break_point(line: str, target: int = 30) -> int:
    """寻找最优断点。优先句末标点(> 25 字),其次逗号(> 25),最后硬断。"""
    if count_display_chars(line) <= target:
        return -1  # 不需要拆

    # 1. 优先找句末标点
    best = -1
    for i, ch in enumerate(line):
        if ch in SENT_END_PUNCT and i >= 25:
            best = i + 1
            break

    if best < 0:
        # 2. 找逗号
        for i, ch in enumerate(line):
            if ch in COMMA_PUNCT and i >= 25:
                best = i + 1
                break

    if best < 0:
        # 3. 硬断:找最近的空格或 30 字位置
        for i in range(min(target, len(line)), target - 5, -1):
            if i < len(line) and line[i] == ' ':
                best = i + 1
                break
        if best < 0:
            best = min(target, len(line))

    return best


def split_line(line: str, target: int = 30) -> list:
    """把一行按 ≤ 30 字拆为多行。"""
    line_no_crlf = line.rstrip('\r\n')
    prefix = '^'  # 内容行都加 ^
    content = line_no_crlf.lstrip('^').lstrip()

    if count_display_chars(content) <= target:
        return [line_no_crlf + '\r\n']

    # 循环拆分
    out = []
    while count_display_chars(content) > target:
        bp = find_break_point(content, target)
        if bp <= 0 or bp >= len(content):
            # 找不到合适的拆点,硬拆
            chunk = content[:target]
            content = content[target:]
        else:
            chunk = content[:bp].rstrip()
            content = content[bp:].lstrip()
        out.append(prefix + chunk + '\r\n')

    if content:
        out.append(prefix + content + '\r\n')
    return out


def reformat_block(block_lines: list, indent: int = 6) -> list:
    """对单个块:加 6 空格缩进 + 分行。"""
    out = []
    for line in block_lines:
        line_no_crlf = line.rstrip('\r\n')
        if not line_no_crlf:
            out.append('\r\n')
            continue
        if line_no_crlf.lstrip().startswith('#'):
            # 块标记行,不缩进
            out.append(line_no_crlf + '\r\n')
            continue
        if line_no_crlf.lstrip().startswith('^{') or line_no_crlf.lstrip().startswith('{'):
            # 段落标题或粗体行
            out.append((' ' * indent) + line_no_crlf.lstrip() + '\r\n')
            continue
        if line_no_crlf.lstrip().startswith('^*'):
            # 列表项
            out.append((' ' * indent) + line_no_crlf.lstrip() + '\r\n')
            continue
        if line_no_crlf.lstrip().startswith('^'):
            # 普通 ^ 行
            content = line_no_crlf.lstrip('^').lstrip()
            split = split_line(content)
            for s in split:
                out.append((' ' * indent) + s)
        else:
            # 其他行(如段落标题 {Settler Actions} 不带 ^)
            out.append((' ' * indent) + line_no_crlf + '\r\n')
    return out


def process_file(lines: list) -> list:
    """处理整文件:按块分隔,每个块重新格式化,块间空行。"""
    blocks = []
    current = []
    current_key = None

    for line in lines:
        s = line.lstrip()
        if BLOCK_RE.match(s):
            if current:
                blocks.append((current_key, current))
            current_key = s.split()[0]
            current = [line]
        else:
            if current_key is None and len(current) < 30:
                # 文件头(注释/说明)
                current_key = '__HEADER__'
            current.append(line)

    if current:
        blocks.append((current_key, current))

    out = []
    for i, (key, blines) in enumerate(blocks):
        if i > 0:
            # 块间空行
            if out and out[-1].strip():
                out.append('\r\n')
        # 块头标记
        first = blines[0]
        out.append(first.rstrip('\r\n') + '\r\n')
        # 块标题(若有):跟在 # 标记后面的一行
        # 这里简化:把剩余行格式化
        if len(blines) > 1:
            rest = blines[1:]
            formatted = reformat_block(rest)
            out.extend(formatted)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', help='输入文件(GB2312,Phase 1 已译)')
    ap.add_argument('--in-place', action='store_true', help='原地修改')
    ap.add_argument('--output', help='输出文件路径')
    args = ap.parse_args()

    if not os.path.exists(args.file):
        print(f'File not found: {args.file}', file=sys.stderr)
        sys.exit(1)

    with open(args.file, 'rb') as f:
        raw = f.read()
    text = raw.decode('gbk')
    lines = text.splitlines(keepends=True)

    new_lines = process_file(lines)
    new_text = ''.join(new_lines)

    if args.in_place:
        target = args.file
    elif args.output:
        target = args.output
    else:
        target = args.file + '.linebreak'

    safe_write_gbk(target, new_text)
    print(f'Wrote: {target} ({len(new_lines)} lines, was {len(lines)})')


if __name__ == '__main__':
    main()