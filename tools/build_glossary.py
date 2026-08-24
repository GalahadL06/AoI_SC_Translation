#!/usr/bin/env python3
"""
从 文明3汉化补丁/汉化/Conquests/Text/ 和 civ3PTW/Text/ 抽取已有译名,生成 GLOSSARY.md。

抽取规则:
    1. 扫描 #BLDG_*/#PRTO_*/#TECH_*/#TERR_*/#GOVT_*/#RACE_*/#GOOD_* 标记
    2. 取标记下一行(英文原名)和接下来多行直到下一个标记
    3. 比对同一 KEY 在 原版 与 汉化 中的内容
    4. 提取原文 → 译文对照
"""
import argparse
import os
import re
import sys


BLOCK_RE = re.compile(
    r'^#(PRTO|BLDG|GCON|TECH|TERR|GOVT|RACE|GOOD|RULE|ERAS|DIFF|ESPN|EXPR|CULT|LEAD|DESC_|GAME_)([A-Za-z0-9_]+)'
)


def collect_terms(src_path: str, zh_path: str):
    """对比 src 和 zh,提取每个 #KEY 的英文原名与中文译名。"""
    if not os.path.exists(src_path) or not os.path.exists(zh_path):
        return []
    with open(src_path, 'rb') as f:
        src_text = f.read().decode('windows-1252', errors='replace')
    with open(zh_path, 'rb') as f:
        zh_text = f.read().decode('gbk', errors='replace')

    def parse(text):
        """返回 [(key_id, key_name, lines), ...]。
        name 仅对 GCON_/RULE_/DESC_ 等有显式名的块抽取;PRTO/BLDG/TECH/TERR/GOVT/RACE/GOOD/ERAS 等块的名称在 BIQ 中,跳过。
        """
        # 这些前缀的块,名称在 BIQ 文件中,Civilopedia 里通常以 ^ 开头或空行
        BIQ_NAME_PREFIXES = {'PRTO', 'BLDG', 'TECH', 'TERR', 'GOVT', 'RACE', 'GOOD', 'ERAS', 'LEAD', 'CULT', 'DIFF', 'ESPN', 'EXPR'}

        blocks = []
        current = None
        for line in text.splitlines():
            m = BLOCK_RE.match(line.lstrip())
            if m:
                if current:
                    blocks.append(current)
                kid = m.group(1) + m.group(2)
                current = (kid, None, [])
                continue
            if current is not None:
                current[2].append(line)
                prefix = current[0].split('_')[0]
                # 仅对非 BIQ 名称块抽取 name
                if current[1] is None and prefix not in BIQ_NAME_PREFIXES:
                    s = line.strip()
                    if s and not s.startswith('^') and not s.startswith(';') and not s.startswith('*'):
                        if not (s.startswith('$') and s.endswith('.') and len(s) < 50):
                            current = (current[0], s, current[2])
        if current:
            blocks.append(current)
        return blocks

    src_blocks = {b[0]: (b[1], b[2]) for b in parse(src_text)}
    zh_blocks = {b[0]: (b[1], b[2]) for b in parse(zh_text)}

    terms = []
    for kid in sorted(set(src_blocks.keys()) & set(zh_blocks.keys())):
        s_name, _ = src_blocks[kid]
        z_name, _ = zh_blocks[kid]
        if s_name and z_name and s_name != z_name:
            terms.append({
                'key': kid,
                'english': s_name,
                'chinese': z_name,
            })
    return terms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True, help='输出 GLOSSARY.md')
    ap.add_argument('--src-root', default='/home/galahadl/文件/Civ3Mods/文明3汉化补丁',
                    help='汉化补丁根目录')
    args = ap.parse_args()

    pairs = [
        ('原版/Conquests/Text/Civilopedia.txt', '汉化/Conquests/Text/Civilopedia.txt'),
        ('原版/Conquests/Text/labels.txt', '汉化/Conquests/Text/labels.txt'),
        ('原版/Conquests/Text/script.txt', '汉化/Conquests/Text/script.txt'),
        ('原版/Conquests/Text/diplomacy.txt', '汉化/Conquests/Text/diplomacy.txt'),
        ('原版/civ3PTW/Text/Civilopedia.txt', '汉化/civ3PTW/Text/Civilopedia.txt'),
        ('原版/civ3PTW/Text/labels.txt', '汉化/civ3PTW/Text/labels.txt'),
        ('原版/civ3PTW/Text/script.txt', '汉化/civ3PTW/Text/script.txt'),
        ('原版/civ3PTW/Text/diplomacy.txt', '汉化/civ3PTW/Text/diplomacy.txt'),
    ]

    all_terms = {}  # english -> chinese
    for src_rel, zh_rel in pairs:
        src_path = os.path.join(args.src_root, src_rel)
        zh_path = os.path.join(args.src_root, zh_rel)
        if not os.path.exists(src_path) or not os.path.exists(zh_path):
            print(f'Skip: {src_rel} or {zh_rel} missing', file=sys.stderr)
            continue
        for t in collect_terms(src_path, zh_path):
            if t['english'] not in all_terms:
                all_terms[t['english']] = (t['chinese'], t['key'])
            else:
                cur, _ = all_terms[t['english']]
                if cur != t['chinese']:
                    # 冲突:记录但保留第一个
                    pass

    # 按 KEY 类型分组
    by_prefix = {}
    for en, (zh, key) in all_terms.items():
        prefix = key.split('_')[0]
        by_prefix.setdefault(prefix, []).append((en, zh, key))

    prefix_labels = {
        'PRTO': '单位(PRTO_*)',
        'BLDG': '建筑(BLDG_*)',
        'TECH': '科技(TECH_*)',
        'TERR': '地形(TERR_*)',
        'GOVT': '政府(GOVT_*)',
        'RACE': '文明(RACE_*)',
        'GOOD': '资源(GOOD_*)',
        'GCON': '游戏概念(GCON_*)',
        'ERAS': '时代(ERAS_*)',
        'RULE': '规则(RULE_*)',
        'LEAD': '领袖(LEAD_*)',
        'CULT': '文化(CULT_*)',
    }

    with open(args.out, 'w', encoding='utf-8') as f:
        f.write('# 术语表(自动从游戏本体汉化抽取)\n\n')
        f.write('> 来源:`文明3汉化补丁/汉化/Conquests/` 与 `civ3PTW/`\n')
        f.write('> 翻译前必须查询。命中 → 强制复用。\n\n')

        for prefix in ['PRTO', 'BLDG', 'TECH', 'TERR', 'GOVT', 'RACE', 'GOOD', 'GCON', 'ERAS', 'RULE', 'LEAD', 'CULT']:
            if prefix not in by_prefix:
                continue
            f.write(f'## {prefix_labels.get(prefix, prefix)}\n\n')
            f.write('| 英文 | 中文 | 标识 | 置信度 |\n')
            f.write('|---|---|---|---|\n')
            for en, zh, key in sorted(by_prefix[prefix]):
                f.write(f'| {en} | {zh} | {key} | high |\n')
            f.write('\n')

    print(f'Wrote: {args.out}', file=sys.stderr)
    print(f'Total terms: {sum(len(v) for v in by_prefix.values())}', file=sys.stderr)


if __name__ == '__main__':
    main()