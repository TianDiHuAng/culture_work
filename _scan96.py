# -*- coding: utf-8 -*-
import json, pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

works_dir = pathlib.Path('data/works')
authors_dir = pathlib.Path('data/authors')
titles = {}
for p in works_dir.glob('*.json'):
    w = json.loads(p.read_text(encoding='utf-8'))
    titles[w['title']] = p.stem

def canon(s):
    s = re.sub(r'[（(][^）)]*[）)]', '', s)
    s = re.sub(r'[《》\s，。、：；！？·?！!\u2014\u2013\-—－／/]+', '', s)
    s = re.sub(r'[\d—–\-]+$', '', s)
    return s

tc = {canon(t): t for t in titles}
print(f"现有作品 {len(titles)} 部\n")
n = 0
for ap in sorted(authors_dir.glob('*.json')):
    a = json.loads(ap.read_text(encoding='utf-8'))
    for mw in a.get('major_works', []):
        if 'work_id' in mw:
            continue
        t = mw.get('title', '')
        note = mw.get('note', '')
        segs = [s.strip() for s in t.split('、')]
        missing = []
        for seg in segs:
            c = canon(seg)
            if c and len(c) >= 2 and c not in tc:
                missing.append(seg)
        if missing:
            n += 1
            print(f"({a['id']}, {a['name']}, {'、'.join(missing)!r}, {note[:70]!r})")
print(f"\n共 {n} 条缺口")
