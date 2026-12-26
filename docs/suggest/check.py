"""補字進度檢查：python3 docs/suggest/check.py ＜代號＞ [＜代號＞…]   列出還沒做的項目
不加代號：列出每個單元還剩幾項。只看題庫檔，不會改任何檔案。"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = os.path.join(HERE, '..', '..', 'src', 'words')
units = [l.split('|')[0] for l in open(os.path.join(WORDS, '_tags.txt'), encoding='utf-8') if '|' in l and l[0] not in '#=']
cards = {}
for u in units:
    cur = None
    for l in open(os.path.join(WORDS, u + '.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('@'):
            f = l[1:].split('|'); w, _, n = f[0].partition('#')
            cur = {'w': w, 'n': n, 'z': f[2], 'file': u, 't': [u] + ([x.strip() for x in f[4].split(',') if x.strip()] if len(f) > 4 else []), 's': 0}
            cards.setdefault(w.lower(), []).append(cur)
        elif l.strip() and l[0] not in '#!' and cur:
            cur['s'] += 1
items = {}
for u in units:
    p = os.path.join(HERE, u + '.txt')
    items[u] = [l.rstrip('\n').split('|') for l in open(p, encoding='utf-8')][1:] if os.path.exists(p) else []
seg = lambda z: {x.strip() for x in z.split('；')}
def find(u, it):
    kind, w, pos, zh, lv, pr, note = it
    cs = cards.get(w.lower(), [])
    m = re.search(r'原在 (\w+)\.txt(?:（@.*?#(\d+)）)?', note) if kind == '掛代號' else None
    if m:
        cs = [c for c in cs if c['file'] == m[1] and (c['n'] == m[2] if m[2] else c['n'] in ('', '1'))]
    else:
        cs = [c for c in cs if seg(c['z']) & seg(zh)]
    return cs
def left(u):
    out = []
    for it in items[u]:
        cs = find(u, it)
        if not any(u in c['t'] and c['s'] >= 5 for c in cs):
            out.append((it, cs))
    return out
args = sys.argv[1:]
bad = [a for a in args if a not in units]
if bad:
    sys.exit('沒有這個代號：' + ', '.join(bad))
if not args:
    t = 0
    for u in units:
        n = len(left(u)); t += n
        print(f'{u:9}{len(items[u]):4} 項，還剩 {n}')
    print('總共還剩', t)
for u in args:
    todo = left(u)
    print(f'## {u}：還剩 {len(todo)} / {len(items[u])}')
    for it, cs in todo:
        x = ''
        if it[0] == '新增' or it[0] == '拆卡':
            o = [v for v in units if v != u and any(j[0] == '掛代號' and j[1].lower() == it[1].lower() and j[3] == it[3] and j[6] == f'這次新增在 {u}.txt' for j in items[v])]
            if o: x = '｜一併掛 ' + ','.join(o)
        if cs: x += '｜現有 ' + '、'.join(f"{c['file']}.txt {c['s']}句" for c in cs)
        print('|'.join(it) + x)
