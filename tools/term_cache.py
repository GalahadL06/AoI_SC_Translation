#!/usr/bin/env python3
"""
术语缓存。JSON 后端。

CLI:
    python3 term_cache.py query <term>           # 查
    python3 term_cache.py add <term> <trans> [--confidence high|low]
    python3 term_cache.py list
    python3 term_cache.py path                   # 打印缓存文件路径

API:
    TermCache().query(term)
    TermCache().add(term, trans, confidence)
"""
import argparse
import json
import os
import sys


DEFAULT_PATH = os.path.join(os.path.dirname(__file__), '.term_cache.json')


class TermCache:
    def __init__(self, path: str = DEFAULT_PATH):
        self.path = path
        self.data = self._load()

    def _load(self):
        if os.path.exists(self.path):
            try:
                with open(self.path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                pass
        return {'terms': {}, 'meta': {'version': 1}}

    def save(self):
        os.makedirs(os.path.dirname(self.path) or '.', exist_ok=True)
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def query(self, term: str):
        """查术语。返回译文或 None。"""
        return self.data['terms'].get(term)

    def add(self, term: str, trans: str, confidence: str = 'high', source: str = None):
        """添加/更新术语。"""
        self.data['terms'][term] = {
            'translation': trans,
            'confidence': confidence,
            'source': source or 'manual',
        }
        self.save()

    def list_all(self):
        return self.data['terms']

    def bulk_load_from_glossary(self, glossary_path: str):
        """从 GLOSSARY.md 批量加载(仅 Markdown 表格)。"""
        if not os.path.exists(glossary_path):
            return 0
        loaded = 0
        with open(glossary_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line.startswith('|') or '---' in line:
                    continue
                parts = [p.strip() for p in line.strip('|').split('|')]
                if len(parts) >= 2 and parts[0] and parts[1]:
                    term = parts[0]
                    trans = parts[1]
                    confidence = parts[2] if len(parts) >= 3 and parts[2] else 'high'
                    if term not in ('英文', '原文', '---'):
                        self.data['terms'][term] = {
                            'translation': trans,
                            'confidence': confidence,
                            'source': 'glossary',
                        }
                        loaded += 1
        self.save()
        return loaded


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--path', default=DEFAULT_PATH, help='缓存文件路径')
    sub = ap.add_subparsers(dest='cmd', required=True)

    p_q = sub.add_parser('query')
    p_q.add_argument('term')

    p_a = sub.add_parser('add')
    p_a.add_argument('term')
    p_a.add_argument('translation')
    p_a.add_argument('--confidence', default='high', choices=['high', 'medium', 'low'])
    p_a.add_argument('--source', default='manual')

    p_l = sub.add_parser('list')
    p_l.add_argument('--filter', help='仅显示匹配的术语')
    p_l.add_argument('--confidence', choices=['high', 'medium', 'low'])

    p_p = sub.add_parser('path')

    p_i = sub.add_parser('import')
    p_i.add_argument('glossary', help='GLOSSARY.md 路径')

    args = ap.parse_args()
    cache = TermCache(args.path)

    if args.cmd == 'query':
        r = cache.query(args.term)
        if r:
            print(f'{args.term} → {r["translation"]}  [{r["confidence"]}]')
        else:
            print(f'{args.term} → (未收录)', file=sys.stderr)
            sys.exit(1)
    elif args.cmd == 'add':
        cache.add(args.term, args.translation, args.confidence, args.source)
        print(f'Added: {args.term} → {args.translation}')
    elif args.cmd == 'list':
        terms = cache.list_all()
        for t, v in sorted(terms.items()):
            if args.filter and args.filter.lower() not in t.lower():
                continue
            if args.confidence and v.get('confidence') != args.confidence:
                continue
            print(f'{t} → {v["translation"]}  [{v.get("confidence", "?")}]')
    elif args.cmd == 'path':
        print(args.path)
    elif args.cmd == 'import':
        n = cache.bulk_load_from_glossary(args.glossary)
        print(f'Imported {n} terms from {args.glossary}')


if __name__ == '__main__':
    main()