# 單字句練

個人用的英文單字練習 PWA：看一句英文、從三個相關單字中選出空格的答案，答對後顯示中文並朗讀整句。單字依主題與難度分類，用間隔重複排程複習。

網址：https://wind110119-svg.github.io/vocab-trainer/
（iPhone 用 Safari 打開 → 分享 → 加入主畫面）

## 檔案
- `index.html`、`sw.js`：由 `src/build.py` 產生，不要直接改
- `src/words/`：題庫，每個主題一個檔案（格式見 `src/words/README.txt`）
- `src/template.html`：頁面程式
- `src/sw.template.js`：離線快取
- `docs/content-prompt.md`：製作題庫的規則（給新對話讀）
- `docs/fix-distractors.md`：重配干擾項的規則
- `manifest.webmanifest`、`icons/`：主畫面圖示與設定

## 建置
```
pip install wordfreq   # 必要：難度分階和新字順序用的使用頻率（環境不允許時加 --break-system-packages）
python3 src/build.py
```

學習紀錄只存在使用者手機的瀏覽器儲存空間，不在這個 repo 裡。
