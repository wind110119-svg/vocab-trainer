"""建置：src/words.txt + src/template.html -> index.html；src/sw.template.js -> sw.js
用法：python3 src/build.py   （在 repo 根目錄執行）
words.txt 格式見檔案開頭註解。會檢查：每張卡 5–8 句、每句剛好一個 [答案]、干擾項不重複且都有中文。"""
import json, re, sys, os, datetime
from collections import Counter
try:
    from wordfreq import zipf_frequency
except ImportError:
    zipf_frequency = lambda w, l: 0
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')

def parse(path):
    tags, words, gloss, errs = [], [], {}, []
    cur_tag = cur = None
    for ln, raw in enumerate(open(path, encoding='utf-8'), 1):
        line = raw.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('%tag|'):
            _, key, name = line.split('|'); tags.append({'k': key, 'n': name}); cur_tag = key; continue
        if line.startswith('!'):
            w, pos, zh = line[1:].split('|'); gloss[w] = [{'p': pos, 'z': zh}]; continue
        if line.startswith('@'):
            w, pos, zh, lvl = line[1:].split('|')
            sn = 0
            if '#' in w:
                w, sn = w.split('#'); sn = int(sn)
            cid = re.sub(r'[^a-z0-9]+', '-', w.lower()).strip('-') + (f'-{sn}' if sn else '')
            cur = {'id': cid, 'w': w, 'sn': sn, 'p': pos, 'z': zh, 'lv': int(lvl), 't': [cur_tag], 's': []}
            words.append(cur); gloss.setdefault(w, []).append({'p': pos, 'z': zh}); continue
        parts = line.split('|')
        if len(parts) != 3:
            errs.append(f'{ln}: 欄位數不對'); continue
        en, zh, ds = parts
        if len(re.findall(r'\[([^\]]+)\]', en)) != 1:
            errs.append(f'{ln}: 需要剛好一個 [答案]：{en}'); continue
        d = [x.strip() for x in ds.split(';')]
        if len(d) != 2 or cur['w'] in d or d[0] == d[1]:
            errs.append(f'{ln}: 干擾項有問題 {d}')
        cur['s'].append({'e': en, 'z': zh, 'd': d})
    merged = {}
    for w in words:
        if w['id'] in merged:
            merged[w['id']]['t'] += w['t']; merged[w['id']]['s'] += w['s']
        else:
            merged[w['id']] = w
    words = list(merged.values())
    for w in words:
        if not 5 <= len(w['s']) <= 8:
            errs.append(f"{w['id']}: {len(w['s'])} 句（需要 5–8）")
        if len(gloss[w['w']]) > 1 and not w['sn']:
            errs.append(f"{w['id']}: 這個字有多個意思，卡片要寫成 #1、#2")
        for s in w['s']:
            for d in s['d']:
                if d not in gloss:
                    errs.append(f"{w['id']}: 干擾項 '{d}' 沒有中文（用 ! 行補上）")
        w['f'] = round(zipf_frequency(w['w'], 'en'), 2)
    return tags, words, gloss, errs

tags, words, gloss, errs = parse(os.path.join(SRC, 'words.txt'))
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
