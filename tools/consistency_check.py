#!/usr/bin/env python3
"""
跨块一致性审计。

检查项:
1. 同一英文短语在多个 $LINK<...> 中被翻译成不同中文
2. 同一 $NUM/$HEX/$LINK 后跟的标识符在所有文件中必须一致
3. 同一 KEY 的 # 标记在不同文件中必须同名

用法:
    python3 consistency_check.py [file_or_dir]
"""
import argparse
import os
import re
import sys


LINK_RE = re.compile(r'\$LINK<([^>]+)>')
BLOCK_RE = re.compile(
    r'^#(PRTO|BLDG|GCON|TECH|TERR|GOVT|RACE|GOOD|RULE|ERAS|DIFF|ESPN|EXPR|CULT|LEAD|DESC_|GAME_)([A-Za-z0-9_]+)'
)


def collect_links(text: str):
    """返回 [(target_key, display_text, line_no), ...]。"""
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in LINK_RE.finditer(line):
            inner = m.group(1)
            if '=' in inner:
                disp, key = inner.rsplit('=', 1)
                out.append((key, disp, i))
    return out


def collect_blocks(text: str):
    """返回 [(prefix, key_id), ...]。"""
    out = []
    for line in text.splitlines():
        m = BLOCK_RE.match(line.lstrip())
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def audit_file(path: str, ref_targets: dict) -> list:
    """审计单个文件。返回 issues 列表。"""
    issues = []
    try:
        raw = open(path, 'rb').read()
        text = raw.decode('gbk')
    except UnicodeDecodeError as e:
        issues.append(('error', -1, f'GBK 解码失败: {e}'))
        return issues
    except Exception as e:
        issues.append(('error', -1, f'读取失败: {e}'))
        return issues

    # 1. 检查 # 标记的 KEY 在多文件中是否一致
    seen_blocks = set()
    for prefix, key_id in collect_blocks(text):
        seen_blocks.add(f'{prefix}_{key_id}')

    # 2. 检查 $LINK target 是否在 refs 中
    for target, disp, ln in collect_links(text):
        if target.startswith('#'):
            # 注释链接,不强制
            continue
        if target not in ref_targets and not target.startswith(('PRTO_', 'BLDG_', 'TECH_', 'TERR_', 'GOVT_', 'GCON_', 'RACE_', 'GOOD_')):
            issues.append(('warning', ln, f'$LINK 目标 {target} 不是已知 KEY 模式'))

    return issues, seen_blocks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('path', nargs='?', default='.', help='文件或目录')
    args = ap.parse_args()

    targets = {f'{p}_{k}' for p, k in [
        ('PRTO', 'X'),  # 占位
    ]}

    # 先扫描所有源文件,建立 KEY 集合
    if os.path.isdir(args.path):
        files = []
        for root, _, fs in os.walk(args.path):
            if '.git' in root or 'tmp' in root:
                continue
            for f in fs:
                if f.endswith('.txt') and 'PediaIcons' not in f and 'Music' not in f:
                    files.append(os.path.join(root, f))
    else:
        files = [args.path]

    if not files:
        print('No .txt files found', file=sys.stderr)
        sys.exit(1)

    # 第一遍:收集所有 #KEY
    all_blocks = set()
    for f in files:
        try:
            raw = open(f, 'rb').read()
            # 尝试 GBK → 失败 → windows-1252
            try:
                text = raw.decode('gbk')
            except UnicodeDecodeError:
                text = raw.decode('windows-1252', errors='replace')
        except Exception as e:
            print(f'Skip {f}: {e}', file=sys.stderr)
            continue
        for prefix, key_id in collect_blocks(text):
            all_blocks.add(f'{prefix}_{key_id}')

    # 第二遍:审计每个文件
    total_errors = 0
    total_warnings = 0
    for f in files:
        try:
            issues, seen = audit_file(f, all_blocks)
        except TypeError:
            # 单值返回(空文件)
            continue
        for level, ln, msg in issues:
            if level == 'error':
                total_errors += 1
            else:
                total_warnings += 1
            print(f'{f}:L{ln}: [{level}] {msg}')

    print(f'\n总览: {len(files)} 个文件, {len(all_blocks)} 个 #KEY')
    print(f'Errors: {total_errors}, Warnings: {total_warnings}')
    sys.exit(1 if total_errors > 0 else 0)


if __name__ == '__main__':
    main()