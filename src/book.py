"""易混淆字手冊：題庫 + src/book_groups.txt -> confuse-book.html
用法：python3 src/book.py [只做含這些字的組…]   （需要 pip install cmudict）
做完要再執行 python3 src/build.py，sw.js 版本更新後手機才會抓到新手冊。"""
import re, sys, glob, os, html
sys.dont_write_bytecode = True
import kk
SRC = os.path.dirname(os.path.abspath(__file__)); C = {}; k = None
for f in glob.glob(SRC + '/words/*.txt'):
    if os.path.basename(f)[0] == '_' or f.endswith('README.txt'): continue
    for l in open(f, encoding='utf-8'):
        l = l.rstrip('\n')
        if l[:1] == '@': k, p, z, *_ = l[1:].split('|'); C[k] = (p, z, [])
        elif l.count('|') == 2 and k: C[k][2].append(l.split('|')[:2])
SAY = {w: 'to ' + w for w in 'lead live alternate refuse reject produce'.split()}  # 一字兩音：加 to 讓語音唸動詞
esc = html.escape
G = []
for l in open(SRC + '/book_groups.txt', encoding='utf-8'):
    l = l.strip()
    if not l or l[0] == '#': continue
    t, _, r = l.rpartition(':'); ws = [w.replace('~', ' ') for w in r.split()]
    if len(sys.argv) > 1 and not set(sys.argv[1:]) & set(ws): continue
    G.append((t or ' / '.join(dict.fromkeys(w.split('#')[0] for w in ws)), ws))
pages = toc = ''
for n, (t, ws) in enumerate(G):
    rows = ''; long = 0
    for w in ws:
        h = w.split('#')[0]; p, z, s = C[w]; en, zh = s[0]; ph = kk.kk(h); long = max(long, len(h) + len(ph))
        plain = re.sub(r'[\[\]]', '', en)
        rows += (f'<div class="row"><b class="w" lang="en">{esc(h)}</b><span class="k">{ph}</span><span class="z"><i>{esc(p)}</i> {esc(z)}</span>'
                 f'<button class="say" data-t="{esc(SAY.get(h, h))}" aria-label="唸 {esc(h)}">🔊</button>'
                 f'<button class="ex" data-t="{esc(plain)}"><span lang="en">{re.sub(r"\[(.+?)\]", r"<b>\1</b>", esc(en))}</span><small>{esc(zh)}</small></button></div>')
    pages += f'<section class="{"long" if long > 21 else ""}"><h1>{esc(t)}</h1><div class="grid">{rows}</div></section>'
    toc += f'<button data-n="{n}"><em>{n+1}</em>{esc(t)}</button>'
T = open(SRC + '/book.template.html', encoding='utf-8').read()
open(os.path.dirname(SRC) + '/confuse-book.html', 'w', encoding='utf-8').write(T.replace('/*PAGES*/', pages).replace('/*TOC*/', toc))
print('手冊', len(G), '頁')
