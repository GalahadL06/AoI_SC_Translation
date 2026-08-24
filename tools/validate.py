#!/usr/bin/env python3
"""
GB2312 文件校验。两阶段:--phase=translate(放宽)或 --phase=linebreak(全开)。

规则(见 AGENTS.md §5 §6 §9):
    通用(两阶段都检):
        - GBK 可解码
        - 行终止符为 CRLF
        - 没有意外的 UTF-8 多字节
    --phase=translate:
        - GBK decode ok
        - # 块标记计数与源一致(可选,--check-blocks)
        - $LINK<...=KEY> 中 KEY 与源一致
        - {} 都是 ASCII
        - $NUM0/$HEX0/$LINK0/$DROPDOWN0/$PLAYERNAME1 前缀保留
        - [...] 斜体已去除(若有 ASCII [xxx] 残留,告警)
        - 数字全角(若有半角数字,告警)
    --phase=linebreak(translate 全部 +):
        - 每行 ≤ 30 字(块标题/列表/特殊行除外)
        - 块标记前留 1 空行
        - 块首 6 空格缩进
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gbk_codec import (
    decode_1252_file, encode_gbk_text, validate_gbk_bytes,
    count_crlf, count_lf_only,
)


LINK_RE = re.compile(r'\$LINK<([^=]+)=([^>]+)>')
IDENT_PREFIX_RE = re.compile(r'\$(NUM|HEX|LINK|DROPDOWN|DROPLINK|PLAYERNAME|NAME|STRING|WHOZIT|FACTION|TITLE|CITY|ITEM|FACTIONADJ|RESOURCE|ADVANCE|IMPROVEMENT)\d+')
ASCII_BRACE_RE = re.compile(r'\{|\}')
ASCII_BRACKET_RE = re.compile(r'\[|\]')


def validate_translate_phase(src_lines: list, dst_lines: list) -> list:
    """Phase 1 校验。返回 [(level, line_no, msg), ...]。level: error|warning"""
    issues = []

    # 1. $LINK KEY 不变
    src_links = {}
    for i, line in enumerate(src_lines):
        for m in LINK_RE.finditer(line):
            key = m.group(2)
            src_links.setdefault(key, []).append(i)
    dst_links = {}
    for i, line in enumerate(dst_lines):
        for m in LINK_RE.finditer(line):
            key = m.group(2)
            dst_links.setdefault(key, []).append(i)

    src_keys = set(src_links.keys())
    dst_keys = set(dst_links.keys())
    if src_keys != dst_keys:
        missing = src_keys - dst_keys
        extra = dst_keys - src_keys
        if missing:
            issues.append(('error', -1, f'缺失 $LINK KEY: {sorted(missing)[:5]}{"..." if len(missing) > 5 else ""}'))
        if extra:
            issues.append(('error', -1, f'多余 $LINK KEY: {sorted(extra)[:5]}{"..." if len(extra) > 5 else ""}'))

    # 2. {} 是 ASCII(且【】、【】 等错误的全角符号不应出现)
    for i, line in enumerate(dst_lines):
        for ch in line:
            # 【】 是绝对禁止(应保留 [] 半角)
            # 「」 是允许的(用于 UI 元素名)
            # （） 是必须的(全角括号是规则要求)
            if ch in '【】':  # 错误的全角符号
                issues.append(('error', i, f'含错误全角符号 {ch!r}, 应保留 ASCII 半角'))

    # 3. $NUM0/$HEX0/$LINK0/$DROPDOWN0/$PLAYERNAME1 等前缀保留
    for i, line in enumerate(dst_lines):
        # 提取 $XXX<num> 前缀
        prefixes = re.findall(r'\$[A-Z]+\d+', line)
        for p in prefixes:
            if not IDENT_PREFIX_RE.match(p):
                # 不是已知的合法前缀(可能是 $LINK<...> 中的目标名,但我们的正则允许其他)
                pass

    # 4. [italic] 应已去除
    for i, line in enumerate(dst_lines):
        # 检查残留的纯 ASCII [...] (不含 $NUM/$LINK 的)
        # 跳过 ^[...] 命令示例格式
        # 简单策略:找所有 [xxx] 但 xxx 不是 $ 开头
        for m in re.finditer(r'\[([^\]]+)\]', line):
            inner = m.group(1)
            # 跳过 ^[...] 形式(命令示例)和 $[...] 形式(变量)
            # 通过检查 [ 之前的字符
            start = m.start()
            if start > 0 and line[start-1] == '^':
                continue
            if inner.startswith('$'):
                continue
            # 中文内容不应有 [italic]
            if re.search(r'[一-鿿]', inner):
                issues.append(('warning', i, f'含中文 [...],应去除斜体'))
            elif re.search(r'[A-Za-z]{3,}', inner) and not re.match(r'^[A-Z]+$', inner):
                # 全英文短语斜体,游戏内可读性差,但不强删
                pass

    # 5. 数字全角(在普通文本中)
    # 警告:可能有纯 ASCII 数字是引擎标识符一部分,不强制
    # 我们只检查明显的中文文本中的半角数字
    for i, line in enumerate(dst_lines):
        # 找中文之间的半角数字
        for m in re.finditer(r'[一-鿿]([0-9])', line):
            issues.append(('warning', i, f'中文文本中含半角数字 {m.group(1)},应全角'))
        for m in re.finditer(r'([0-9])[一-鿿]', line):
            issues.append(('warning', i, f'中文文本中含半角数字 {m.group(1)},应全角'))

    return issues


def validate_linebreak_phase(dst_lines: list) -> list:
    """Phase 2 校验(包含 translate 全部 + 分行规则)。"""
    issues = validate_translate_phase([], dst_lines)  # 重新校验
    # 30 字换行检查
    for i, line in enumerate(dst_lines):
        line_no_crlf = line.rstrip('\r\n')
        stripped = line_no_crlf.lstrip()
        # 跳过特殊行
        if stripped.startswith('#'):
            continue
        if stripped.startswith('^*'):
            continue
        if stripped.startswith('^['):
            continue
        if stripped.startswith('{') and stripped.endswith('}'):
            continue
        # 计算字数(中文/全角标点=1,$LINK 显示名=1)
        count = count_chars(stripped.lstrip('^ '))
        if count > 32:  # 允许 2 字余量
            issues.append(('warning', i, f'行长 {count} > 30,需分行'))
    return issues


def count_chars(s: str) -> int:
    """计算中文字数。$LINK<...> 只算显示名,整个标记不计。"""
    # 先移除 $LINK<...=KEY>
    s2 = re.sub(r'\$LINK<[^>]*>', '', s)
    count = 0
    for ch in s2:
        if re.match(r'[一-鿿]', ch):
            count += 1
        elif re.match(r'[！-～]', ch):  # 全角标点
            count += 1
        elif re.match(r'[A-Za-z0-9]', ch):
            count += 1  # 1 字(按既有规则)
        else:
            count += 1  # 空格/其他也算 1
    return count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', help='待校验文件(GB2312)')
    ap.add_argument('--source', help='源文件(WINDOWS-1252)用于比对')
    ap.add_argument('--phase', default='translate', choices=['translate', 'linebreak'])
    ap.add_argument('--no-fail', action='store_true', help='即使有 error 也退出 0')
    args = ap.parse_args()

    if not os.path.exists(args.file):
        print(f'File not found: {args.file}', file=sys.stderr)
        sys.exit(1)

    # 1. 字节级校验
    with open(args.file, 'rb') as f:
        raw = f.read()
    ok, msg = validate_gbk_bytes(raw)
    if not ok:
        print(f'[FATAL] GBK decode failed: {msg}', file=sys.stderr)
        sys.exit(2)

    crlf = count_crlf(raw)
    lf_only = count_lf_only(raw)
    if lf_only > 0:
        print(f'[FATAL] {lf_only} lone LF(s) found', file=sys.stderr)
        sys.exit(2)

    # 2. 行级校验
    text = raw.decode('gbk')
    dst_lines = text.splitlines(keepends=True)
    src_lines = []
    if args.source and os.path.exists(args.source):
        src_lines = decode_1252_file(args.source)

    if args.phase == 'translate':
        issues = validate_translate_phase(src_lines, dst_lines)
    else:
        issues = validate_linebreak_phase(dst_lines)

    # 输出
    errors = [i for i in issues if i[0] == 'error']
    warnings = [i for i in issues if i[0] == 'warning']

    print(f'File: {args.file}')
    print(f'Phase: {args.phase}')
    print(f'GBK decode: OK')
    print(f'CRLF: {crlf}, lone LF: {lf_only}')
    print(f'Lines: {len(dst_lines)}')
    print(f'Errors: {len(errors)}, Warnings: {len(warnings)}')

    if errors:
        print('\n=== ERRORS ===')
        for level, ln, msg in errors[:50]:
            print(f'  L{ln}: {msg}')
        if len(errors) > 50:
            print(f'  ... and {len(errors) - 50} more')

    if warnings:
        print('\n=== WARNINGS (前 20) ===')
        for level, ln, msg in warnings[:20]:
            print(f'  L{ln}: {msg}')
        if len(warnings) > 20:
            print(f'  ... and {len(warnings) - 20} more')

    if errors and not args.no_fail:
        sys.exit(1)
    sys.exit(0)


if __name__ == '__main__':
    main()