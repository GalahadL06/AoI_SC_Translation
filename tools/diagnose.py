#!/usr/bin/env python3
import sys
import re

def diagnose(src_path, dst_path):
    src = open(src_path, 'rb').read().decode('windows-1252')
    dst = open(dst_path, 'rb').read().decode('gbk')
    src_lines = src.splitlines(); dst_lines = dst.splitlines()

    n = min(len(src_lines), len(dst_lines))
    if len(src_lines) != len(dst_lines):
        print(f'WARN: 行数不一致 src={len(src_lines)} dst={len(dst_lines)}')

    issues = 0

    # 1. 空行不对齐
    misalign = [(i+1) for i in range(n) if (not src_lines[i].strip()) != (not dst_lines[i].strip())]
    if misalign:
        print(f'❌ 空行不对齐: {len(misalign)} 行: {misalign[:10]}')
        issues += len(misalign)
    else:
        print('✓ 空行对齐')

    # 2. 块标记不对齐(排除 #ADVISOR 行,因为 ADVISOR 行的 Domestic/Military 是允许翻译的)
    tag_mis = [(i+1, src_lines[i].strip(), dst_lines[i].strip())
               for i in range(n) if src_lines[i].strip().startswith('#') and dst_lines[i].strip().startswith('#')
               and src_lines[i].strip() != dst_lines[i].strip()
               and not src_lines[i].strip().startswith('#ADVISOR ')]
    if tag_mis:
        print(f'❌ 块标记不对齐: {len(tag_mis)} 行: {tag_mis[:5]}')
        issues += len(tag_mis)
    else:
        print('✓ 块标记对齐')

    # 3. 注释行不对齐
    cmt_mis = [(i+1, src_lines[i].strip(), dst_lines[i].strip())
               for i in range(n) if src_lines[i].strip().startswith(';') and dst_lines[i].strip().startswith(';')
               and src_lines[i].strip() != dst_lines[i].strip()]
    if cmt_mis:
        print(f'❌ 注释行不对齐: {len(cmt_mis)} 行: {cmt_mis[:5]}')
        issues += len(cmt_mis)
    else:
        print('✓ 注释行对齐')

    # 4. 严重不忠实
    severe = []
    for i in range(n):
        s = src_lines[i].strip(); d = dst_lines[i].strip()
        if not s or s.startswith((';', '#')): continue
        if not d or d.startswith((';', '#')): continue
        if len(s) > 100 and len(d) < 25:
            severe.append(i+1)
    if severe:
        print(f'❌ 严重不忠实: {len(severe)} 行: {severe[:10]}')
        issues += len(severe)
    else:
        print('✓ 严重不忠实: 0')

    # 4.5 句中省略号(偷懒截断:src无...,dst有...,省略号后还有内容)
    mid_ell = []
    valid_connectors = set('但而并且后因此所说不虽虽然后来不过并以要')
    for i in range(n):
        s = src_lines[i].strip(); d = dst_lines[i].strip()
        if not d or d.startswith((';', '#')): continue
        if not s or s.startswith((';', '#')): continue
        # src 是否有 ... 或 …(合法)
        if '...' in s or '…' in s: continue
        idx = d.find('……')
        while idx != -1:
            rest = d[idx + 2:].strip()
            if rest:
                first_char = rest[0] if rest else ''
                is_legal = first_char in valid_connectors
                if rest and rest[0] in ',;:！？!?':
                    is_legal = True
                if not is_legal:
                    mid_ell.append(i+1)
            idx = d.find('……', idx + 2)
    if mid_ell:
        print(f'❌ 句中省略号(src无...,dst句中用……): {len(mid_ell)} 行: {mid_ell[:10]}')
        issues += len(mid_ell)
    else:
        print('✓ 句中省略号: 0')

    # 5. 截断
    trunc = []
    for i in range(n):
        s = src_lines[i].strip(); d = dst_lines[i].strip()
        if not s or s.startswith((';', '#')): continue
        if not d or d.startswith((';', '#')): continue
        if not d.endswith('……'): continue
        e = s.rstrip('",')
        if e.endswith(('...', '…')) or not e: continue
        if e[-1] in '.!?':
            trunc.append(i+1)
    if trunc:
        print(f'❌ 截断: {len(trunc)} 行: {trunc[:10]}')
        issues += len(trunc)
    else:
        print('✓ 截断: 0')

    # 6. 英文残留 (dst 含英文但不含中文)
    eng_res = []
    for i in range(n):
        s = src_lines[i].strip(); d = dst_lines[i].strip()
        if not s or s.startswith((';', '#')): continue
        if not d or d.startswith((';', '#')): continue
        has_chinese = any('一' <= c <= '鿿' for c in d)
        # 还要有实际英文字符(不只是引号或符号)
        has_english_words = bool(re.search(r'[a-zA-Z]{4,}', d))
        if not has_chinese and has_english_words:
            eng_res.append(i+1)
    if eng_res:
        print(f'❌ 英文残留(长英文短语无中文): {len(eng_res)} 行: {eng_res[:10]}')
        for ln in eng_res[:10]:
            print(f'  L{ln}: {dst_lines[ln-1][:80]}')
        issues += len(eng_res)
    else:
        print('✓ 英文残留: 0')

    # 7. 变量不一致(规范化后)
    src_vars = []; dst_vars = []
    for i in range(n):
        s = src_lines[i]; d = dst_lines[i]
        if not s.strip() or s.strip().startswith((';', '#')):
            src_vars.append(None); dst_vars.append(None); continue
        if not d.strip() or d.strip().startswith((';', '#')):
            src_vars.append(None); dst_vars.append(None); continue
        sv = set(re.findall(r'\$([A-Z]+J?)(\d?)', s))
        dv = set(re.findall(r'\$([A-Z]+J?)(\d?)', d))
        src_vars.append(sv); dst_vars.append(dv)

    def fix_v(vs):
        return set(('PLAYER', n) if v == 'PLAYR' else
                   ('CIVADJ', n) if v == 'CIVDJ' else
                   (v, n) for v, n in vs)
    bad = [i+1 for i, (sv, dv) in enumerate(zip(src_vars, dst_vars))
           if sv is not None and dv is not None
           and fix_v(sv) != fix_v(dv)
           and not fix_v(sv).issubset(fix_v(dv))
           and not fix_v(dv).issubset(fix_v(sv))]
    # 排除 src 笔误
    def is_typo(line_src):
        return '$CIVDJ' in line_src or '$PLAYR ' in line_src
    filtered = [ln for ln in bad if not is_typo(src_lines[ln-1])]
    if filtered:
        print(f'❌ 变量不一致(规范化后): {len(filtered)} 行: {filtered[:10]}')
        issues += len(filtered)
    else:
        print('✓ 变量不一致: 0(规范化后)')

    print('=' * 60)
    print(f'总问题数: {issues}')
    return issues

if __name__ == '__main__':
    src = sys.argv[1] if len(sys.argv) > 1 else '/home/galahadl/文件/Civ3Mods/AOI/AoI/text/diplomacy.txt'
    dst = sys.argv[2] if len(sys.argv) > 2 else '/home/galahadl/文件/Civ3Mods/Translated/AOI/AoI/text/diplomacy.txt'
    diagnose(src, dst)