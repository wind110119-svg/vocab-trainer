"""單字手冊：題庫 + src/books/＜主題代號＞.txt -> ＜主題代號＞-book.html，並更新選主題頁 handbook.html
用法：python3 src/book.py   （需要 pip install cmudict），再執行 python3 src/build.py，手機才會抓到新版。
新增主題：1. 建立 src/books/＜代號＞.txt（一行一頁，格式參考 confuse.txt）
         2. 在 src/sw.template.js 的 SHELL 加上 '＜代號＞-book.html'（離線用）"""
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
T = open(SRC + '/book.template.html', encoding='utf-8').read(); OUT = os.path.dirname(SRC); items = ''
for line in open(SRC + '/words/_tags.txt', encoding='utf-8'):
    if '|' not in line or line[0] == '#': continue
    tag, name = line.strip().split('|')
    if not os.path.exists(f'{SRC}/books/{tag}.txt'): continue
    G = []
    for l in open(f'{SRC}/books/{tag}.txt', encoding='utf-8'):
        l = l.strip()
        if not l or l[0] == '#': continue
        t, _, r = l.rpartition(':'); ws = [w.replace('~', ' ') for w in r.split()]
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
    page = T.replace('/*PAGES*/', pages).replace('/*TOC*/', toc).replace('/*NAME*/', name).replace('/*KEY*/', tag + '-book')
    open(f'{OUT}/{tag}-book.html', 'w', encoding='utf-8').write(page)
    items += f'<a href="{tag}-book.html">{name}<small>{len(G)} 頁</small></a>'
    print('手冊', name, len(G), '頁')
M = open(SRC + '/handbook.template.html', encoding='utf-8').read()
open(OUT + '/handbook.html', 'w', encoding='utf-8').write(M.replace('/*ITEMS*/', items))
