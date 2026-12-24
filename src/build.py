"""建置：src/words/*.txt + src/template.html -> index.html；src/sw.template.js -> sw.js
用法：python3 src/build.py   （在 repo 根目錄執行）
題庫格式見 src/words/README.txt。會檢查：每張卡 5–15 句、每句剛好一個 [答案]、干擾項不重複且都有中文。"""
import json, re, sys, os, datetime
from collections import Counter
try:
    from wordfreq import zipf_frequency
except ImportError:  # 沒有頻率資料，難度分階和新字順序都會錯，所以不能建置
    sys.exit('缺少 wordfreq，請先執行：pip install --break-system-packages wordfreq')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')

# app 顯示的難度分四階：1 頻繁、2 常用、3 中階、4 少見。題庫檔的難度（1 常見、2 中等、3 較少見）是人工判斷：
# 3 直接是少見；1 和 2 合起來，依「使用頻率＋人工難度」重新分成三階。
# 片語的頻率是用單字推算的、多義字的第二個以後意思查不到各自的頻率，都會偏高，所以扣分。
def score(w):
    return round(zipf_frequency(w['w'], 'en') + (w['lv'] == 1) - .8 * bool(re.search('[ -]', w['w'])) - .8 * (w['sn'] > 1), 2)
def tier(w):
    return 4 if w['lv'] == 3 else 1 if w['f'] >= 4.8 else 2 if w['f'] >= 3.9 else 3

def parse(wdir):
    tags, words, gloss, errs, seen, group = [], [], {}, [], {}, ''
    for line in open(os.path.join(wdir, '_tags.txt'), encoding='utf-8'):
        line = line.strip()
        if line.startswith('='):
            group = line[1:].strip()
        elif line and not line.startswith('#'):
            k, n = line.split('|'); tags.append({'k': k, 'n': n, 'g': group})
    keys = {t['k'] for t in tags}
    for f in os.listdir(wdir):
        if f.endswith('.txt') and not f.startswith('_') and f != 'README.txt' and f[:-4] not in keys:
            errs.append(f'{f}: 不在 _tags.txt 的主題清單裡')
    files = [('_gloss.txt', None)] + [(t['k'] + '.txt', t['k']) for t in tags]
    for fname, tag in files:
        path = os.path.join(wdir, fname)
        if not os.path.exists(path):
            continue
        cur = None
        for ln, raw in enumerate(open(path, encoding='utf-8'), 1):
            line = raw.rstrip('\n')
            where = f'{fname}:{ln}'
            if not line.strip() or line.startswith('#'):
                continue
            if line.startswith('!'):
                w, pos, zh = line[1:].split('|'); gloss.setdefault(w, []).append({'p': pos, 'z': zh}); continue
            if line.startswith('@'):
                f = line[1:].split('|')
                if len(f) not in (4, 5):
                    errs.append(f'{where}: 卡片欄位數不對'); cur = None; continue
                w, pos, zh, lvl = f[:4]
                extra = [x.strip() for x in f[4].split(',')] if len(f) == 5 and f[4].strip() else []
                for x in extra:
                    if x not in keys: errs.append(f'{where}: 主題代號 {x} 不存在')
                sn = 0
                if '#' in w:
                    w, sn = w.split('#'); sn = int(sn)
                cid = re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-') + (f'-{sn}' if sn else '')
                if cid in seen:
                    errs.append(f'{where}: {cid} 已經在 {seen[cid]} 定義過'); cur = None; continue
                seen[cid] = where
                cur = {'id': cid, 'w': w, 'sn': sn, 'p': pos, 'z': zh, 'lv': int(lvl), 't': [tag] + extra, 's': []}
                words.append(cur); gloss.setdefault(w, []).append({'p': pos, 'z': zh}); continue
            if cur is None:
                errs.append(f'{where}: 句子前面沒有卡片'); continue
            parts = line.split('|')
            if len(parts) != 3:
                errs.append(f'{where}: 句子欄位數不對'); continue
            en, zh, ds = parts
            if len(re.findall(r'\[([^\]]+)\]', en)) != 1:
                errs.append(f'{where}: 需要剛好一個 [答案]：{en}'); continue
            d = [x.strip() for x in ds.split(';')]
            if len(d) != 2 or cur['w'] in d or d[0] == d[1]:
                errs.append(f'{where}: 干擾項有問題 {d}')
            cur['s'].append({'e': en, 'z': zh, 'd': d})
    first = {}
    for w in words:
        for s in w['s']:
            k = re.sub(r'[\[\]]', '', s['e']).lower()
            if k in first:
                errs.append(f"{w['id']}: 句子和 {first[k]} 重複：{s['e']}")
            first.setdefault(k, w['id'])
    for w in words:
        if not 5 <= len(w["s"]) <= 15:
            errs.append(f"{w['id']}: {len(w['s'])} 句（需要 5–15）")
        if len(gloss[w['w']]) > 1 and not w['sn']:
            errs.append(f"{w['id']}: 這個字有多個意思，卡片要寫成 #1、#2")
        for s in w['s']:
            for d in s['d']:
                if d not in gloss:
                    errs.append(f"{w['id']}: 干擾項 '{d}' 沒有中文（在 _gloss.txt 用 ! 行補上）")
        w['f'] = score(w); w['lv'] = tier(w)
    return tags, words, gloss, errs

# 同一個干擾項在一個主題檔裡最多佔幾成（功能詞本來字就少，放寬）；看太多次，不懂答案也能用刪去法猜
LIMIT = {'link': .08, 'prep': .08}
def overused(words):
    out = []
    for t in dict.fromkeys(w['t'][0] for w in words):
        c = Counter(d for w in words if w['t'][0] == t for s in w['s'] for d in s['d'])
        n = sum(c.values()); top = int(n * LIMIT.get(t, .04))
        bad = [f'{d} {v}' for d, v in c.most_common() if v > top]
        if n >= 300 and bad:
            out.append(f"⚠ {t}.txt 干擾項重複太多（每個最多 {top} 次）：{'、'.join(bad)}")
    return out

tags, words, gloss, errs = parse(os.path.join(SRC, 'words'))
if errs:
    print('\n'.join(errs)); sys.exit(1)
build = datetime.datetime.now().strftime('%Y%m%d-%H%M')
data = json.dumps({'tags': tags, 'words': words, 'gloss': gloss}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
html = open(os.path.join(SRC, 'template.html'), encoding='utf-8').read().replace('/*DATA*/', data).replace('/*BUILD*/', build)
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(html)
sw = open(os.path.join(SRC, 'sw.template.js'), encoding='utf-8').read().replace('/*BUILD*/', build)
open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8').write(sw)
print('build', build, '|', len(words), '張卡', sum(len(w['s']) for w in words), '句',
      dict(Counter(t for w in words for t in w['t'])))
print('難度', '、'.join(f"{n} {sum(w['lv'] == i for w in words)}" for i, n in enumerate(('頻繁', '常用', '中階', '少見'), 1)))
print('\n'.join(overused(words)))
