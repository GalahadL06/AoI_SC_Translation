#!/usr/bin/env python3
"""
机械分行脚本 - 用户版本

策略:
- 逐行扫描 dst
- 遇到中文字数 > 30 字的 ^ 内容行, 触发分行
- 在 30 字附近找最优断点 (优先句末标点, 其次逗号, 最后硬断)
- 拆分为多行
- 新行不加 ^ 前缀 (让引擎自动 word wrap)
- 保留 src 已有 ^ 和 {} [] 等标记
- 跳过: 段标题(^{...}), 列表项(^*), 块标记(#), 注释(;)
- 报告进度
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gbk_codec import safe_write_gbk


# 渲染标记(不动内容)
SKIP_PREFIXES = (
    '#',  # 块标记
    ';',  # 注释
    '^*',  # 列表项
    '^{',  # 段落标题
    '{',  # 粗体标题
)

# 句末标点 (优先断点)
SENT_END_PUNCT = set('。！？.!?;；:：')
# 逗号 (次优断点)
COMMA_PUNCT = set(',，')


def count_cn(line: str) -> int:
    """计算中文字数(排除渲染标记)。

    $LINK<...> 只算显示名
    {xxx} 粗体标记删除但保留内容
    [xxx] 斜体标记删除但保留内容
    #XXX 块标记删除
    ^ 行前缀删除
    """
    s = line
    s = re.sub(r'\$LINK<[^>]*>', '', s)
    s = re.sub(r'\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'\[([^\[\]]*)\]', r'\1', s)
    s = re.sub(r'#[A-Za-z_][A-Za-z0-9_.\-]*', '', s)
    s = re.sub(r'\^', '', s)
    return len(s)


def find_break_point(line: str, target: int = 30) -> int:
    """在 target 附近寻找最优断点。

    优先级:
    1. 句末标点(。！？.!?;；:：) 在 target-5 到 target+5 之间
    2. 逗号(,，) 同范围
    3. 硬断: target 位置

    返回断点位置 (字符索引), -1 表示不拆
    """
    if count_cn(line) <= target:
        return -1

    # 1. 句末标点 (优先)
    # 在 target-5 到 target+2 之间找
    best = -1
    best_score = 0
    for i, ch in enumerate(line):
        if ch in SENT_END_PUNCT and i >= target - 10 and i <= target + 5:
            # 越接近 target 越好
            score = 100 - abs(i - target)
            if score > best_score:
                best_score = score
                best = i + 1

    if best < 0:
        # 2. 逗号
        for i, ch in enumerate(line):
            if ch in COMMA_PUNCT and i >= target - 5 and i <= target + 5:
                score = 50 - abs(i - target)
                if score > best_score:
                    best_score = score
                    best = i + 1

    if best < 0:
        # 3. 硬断 target 位置
        best = min(target, len(line))

    return best


def split_long_line(line: str, target: int = 30) -> list:
    """把一行拆为多行。

    返回不含 CRLF 的纯内容列表。
    """
    # 不带前缀 (^ 前缀由 reformat 处理)
    content = line.lstrip('^').lstrip()

    if count_cn(content) <= target:
        return [content]

    out = []
    while count_cn(content) > target:
        bp = find_break_point(content, target)
        if bp <= 0 or bp >= len(content):
            chunk = content[:target]
            content = content[target:]
        else:
            chunk = content[:bp].rstrip()
            content = content[bp:].lstrip()
        out.append(chunk)

    if content:
        out.append(content)

    return out


def reformat_file(lines: list, target: int = 30) -> tuple:
    """处理整文件。

    返回:
      (new_lines, modified_count, processed_lines)
      - new_lines: 新行列表 (不含 CRLF)
      - modified_count: 修改的行数
      - processed_lines: 处理的所有行数
    """
    out = []
    modified = 0
    processed = 0
    long_line_count = 0

    for line in lines:
        line_no_crlf = line.rstrip('\r\n')
        s = line_no_crlf.lstrip()

        # 跳过块标记/注释/特殊行
        if not s:
            out.append(line_no_crlf)
            continue

        if s.startswith('#') or s.startswith(';'):
            out.append(line_no_crlf)
            continue

        if s.startswith('^*'):
            out.append(line_no_crlf)
            continue

        if s.startswith('^{') or s.startswith('{'):
            out.append(line_no_crlf)
            continue

        processed += 1

        # 普通 ^ 内容行
        if s.startswith('^'):
            # 去掉 ^ 前缀计算字数
            content = s[1:].lstrip()
            n = count_cn(content)
            if n > target:
                # 长行: 分行
                long_line_count += 1
                chunks = split_long_line(content, target)
                # 第一行保留 ^ (与 src 一致), 后续行不加 ^ (让引擎 word wrap)
                out.append('^' + chunks[0])
                for chunk in chunks[1:]:
                    out.append(chunk)
                modified += 1
            else:
                # 短行: 保持原样
                out.append(line_no_crlf)
        else:
            # 不以 ^ 开头的行 (可能是续行, 段标题等)
            out.append(line_no_crlf)

    return out, modified, processed, long_line_count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', help='输入文件(GBK)')
    ap.add_argument('--target', type=int, default=30, help='目标字数 (默认 30)')
    ap.add_argument('--min-difference', type=int, default=1, help='最少差异 (默认 1)')
    ap.add_argument('--in-place', action='store_true', help='原地修改')
    ap.add_argument('--output', help='输出文件路径')
    ap.add_argument('--dry-run', action='store_true', help='只报告, 不写文件')
    args = ap.parse_args()

    if not os.path.exists(args.file):
        print(f'File not found: {args.file}', file=sys.stderr)
        sys.exit(1)

    with open(args.file, 'rb') as f:
        raw = f.read()
    text = raw.decode('gbk')
    lines = text.splitlines(keepends=True)

    new_lines, modified, processed, long_line_count = reformat_file(lines, args.target)

    new_text = '\r\n'.join(new_lines) + '\r\n'

    print(f'=== 机械分行 (用户版) ===')
    print(f'目标字数: {args.target}')
    print(f'输入行数: {len(lines)}')
    print(f'输出行数: {len(new_lines)}')
    print(f'处理行数: {processed}')
    print(f'> {args.target} 字的长行: {long_line_count}')
    print(f'实际分行行数: {modified}')
    print(f'差异: {len(new_lines) - len(lines):+d} 行')

    if args.dry_run:
        print('\n[DRY RUN] 不写文件')
        return

    if args.in_place:
        target_path = args.file
    elif args.output:
        target_path = args.output
    else:
        target_path = args.file + '.linebreak'

    safe_write_gbk(target_path, new_text)
    print(f'\n写入: {target_path}')


if __name__ == '__main__':
    main()
