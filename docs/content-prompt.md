# 題庫製作說明（給負責製作題庫的對話）

每個新對話只做一個主題。使用者會告訴你主題代號，例如「做 mail 主題」。

## 背景
- 這是使用者自己用的 iOS PWA，用來增加英文詞彙量。使用者是台灣液壓精密機械公司研發部的機械設計工程師，詞彙量不大。例句盡量貼近製造業、機械、商務往來的實際情境（生活類主題除外，見下方主題表）。
- 題型：畫面顯示一句英文，答案處是空格，下方三個單字選項。中文翻譯在答對後才顯示，所以「只看英文」時答案必須唯一。
- 格式與建置規則：`src/words/README.txt`（格式）、`src/build.py`（建置與檢查）、`src/words/_tags.txt`（主題代號與首頁分類）。開始前先讀這幾個檔案，並看 `src/words/link.txt`、`buy.txt`、`hyd.txt` 當範例。
- 這個主題的檔案是 `src/words/＜代號＞.txt`。

## 數量
- 約 150 張卡（主題表另有寫的，依主題表）
- 每張卡 6 句；常見又容易混淆的字給 8 句以上（上限 15）
- 難度：1 常見、2 中等、3 較少見。參考該字在這個領域的常見程度和一般英文頻率。app 裡顯示的四階（頻繁、常用、中階、少見）由 build.py 自動換算，題庫檔照樣只寫 1、2、3。
- 主題表標「已有內容」的主題：保留現有內容（可以修正明顯有問題的句子），每張卡補到 6 句以上，並新增卡片到目標數量。列清單時，把既有的字和新增的字分開列；在其他主題已經有的字也另外列出。

## 品質規則
1. 只看英文時，答案必須唯一。兩個干擾項放進空格後，要在文法上或語意上明顯不通。
2. 干擾項要跟主題相關，最好詞性相同，看起來有點道理但填進去不對，讓使用者順便學到。不能等於答案，兩個也不能相同。
   - 同一個干擾項不要一直重複用，不然使用者看熟了，不懂答案也能用刪去法猜。build.py 會列出超過上限的字（一個主題檔裡最多佔 4%，link 和 prep 8%），推送前要把自己主題的 ⚠ 清到沒有。同一張卡也要輪換，6 句至少用 4 個不同的干擾項。
3. 干擾項必須有中文：優先用題庫裡已有的字；沒有的話，在 `src/words/_gloss.txt` 加 `!單字|詞性|中文`。
4. 句子 8–20 個字，自然、真實，同一張卡的句子要換不同情境和句型，不要只換名詞。
5. 中文翻譯用台灣慣用的繁體中文，翻整句，要自然，不要逐字翻。
6. 答案用 [實際字形] 標出，例如 [quotes]、[revised]、句首的 [However]。
7. 多義字：中文要換一個完全不同的詞才拆卡（`@since#1`、`@since#2`），每個意思各自 6 句。同一個核心意思只是詞性不同的，不拆。
8. 跨主題重複：新增每個字之前，先搜尋 `src/words/` 裡有沒有 `@字|` 或 `@字#`。已經有的話，不要重新定義，改做這兩件事：
   - 在那張卡的第 5 欄加上這個主題的代號。
   - 在那張卡補 3–4 句這個主題情境的新句子。之前就掛了這個主題代號、但這個主題情境的句子不到 3 句的卡，也要補。
   - 新句子一律加在那張卡的**最後面**，不要插在中間，也不要改動原有句子的順序（app 的標記是靠句子順序對應的）。
   - 一張卡最多 15 句，快滿的話補到 15 句為止。
   - 中文意思要和那張卡相同。這個主題用的是另一個意思時，照第 7 點拆成新的一張卡，不要把不同意思的句子放在一起。
   - 這個字和這個主題無關就跳過，不要硬加。
   - phv、idiom 這類不分情境的主題，補和原有句子不同場合的句子（例如原本都是工作，就補日常生活）。
   - 補的句子一樣要符合上面的品質規則，不能讓那個主題檔多出新的 ⚠。

## 做法
1. 先列出全部的字和它們的難度、要不要拆卡，給使用者看過再開始寫句子。
2. 第一次建置前先執行 `pip install --break-system-packages wordfreq`（沒裝就不能建置）。每寫完約 30 張卡，就執行 `python3 src/build.py`，修到沒有錯誤為止。
3. 全部寫完後自己逐句複查一次：只看英文時，兩個干擾項真的都填不進去嗎？中文自然嗎？
4. 推送到 main：提交前一定要執行 build.py，並把 `index.html` 和 `sw.js` 跟題庫檔一起提交（sw.js 裡的版本號沒變，手機 app 就不會出現「有新版本」）。先 `git pull --rebase`；如果 index.html 或 sw.js 衝突，重新執行 build.py、git add，再 `git rebase --continue`。
   - 重新建置時如果出現「已經在 ○○ 定義過」，表示其他對話剛加了同一個字：刪掉自己這張卡，改在對方那張卡的第 5 欄加上自己的主題代號，並從自己的句子挑 3–4 句補到對方那張卡的最後面，總數不超過 15 句。
   - 你在其他主題檔補句子時，可能有另一個對話正在改同一個檔案的干擾項。衝突時，原有的句子保留對方的版本，再把你的代號和新句子加回去。
   - `_gloss.txt` 衝突時，兩邊新增的行都保留，刪掉重複的行。
5. 不要修改 `src/template.html`、`src/sw.template.js`、`src/build.py`、`src/words/_tags.txt`、這份說明。需要改的話，告訴使用者原因就好。
6. 如果對話快滿了還沒做完：先把已完成、通過 build.py 檢查的部分推送，再告訴使用者做到哪張卡、下一個對話要從哪裡繼續。

## 完成後回報
卡片數、句子數、難度分布、新加的 _gloss 字、加了主題代號的既有卡片（各補了幾句），以及自己覺得比較沒把握的題目。

## 主題表

| 代號 | 名稱 | 範圍 |
|---|---|---|
| link | 連接與轉折詞 | 連接詞、轉折語、因果／對比／條件／時間／目的等連接用語（however, therefore, although, unless, as long as, in order to…）。常用的這類字不到 150 個，以實際常用的數量為準，大約 70–100 張卡，多義的要拆卡。 **已有內容。** |
| buy | 報價與採購 | 詢價、報價、議價、下單、付款條件、交期、訂金、發票、供應商管理、合約、庫存等採購往來用語。 **已有內容。** |
| hyd | 液壓與氣壓 | 液壓與氣壓系統的元件、參數、故障與維修用語（cylinder, valve, pump, pressure, flow rate, seal, accumulator, solenoid valve…）。 **已有內容。** |
| mail | 商務郵件 | 商務 email 常用的字與說法：開頭、附件、確認、追蹤、請求、道歉、感謝、結尾（attached, regarding, clarify, confirm, follow up, appreciate…）。片語也可以收，例如 at your earliest convenience。 |
| meeting | 會議 | 開會、議程、討論、決議、會議記錄、報告、提案、意見表達（agenda, minutes, postpone, consensus, propose, action item…）。 |
| verb | 高頻抽象動詞 | 工作文件、郵件、報告裡大量出現的抽象動詞（provide, require, ensure, maintain, indicate, perform, obtain, determine…）。 |
| mech | 機械通用 | 機械設計與機械元件的通用字（bearing, shaft, gear, torque, clearance, fastener, bracket, spring, coupling, lubricate…）。液壓氣壓專用字已在 hyd，不要重複。 |
| qc | 品質管理 | 品質檢驗、量測、不良處理、稽核、ISO、矯正預防（inspection, tolerance, defect, nonconformance, calibration, audit, root cause…）。 |
| drawing | 工程圖面 | 工程圖與 CAD/PDM 相關用語（dimension, chamfer, section view, datum, revision, tolerance zone, assembly drawing, BOM, ECN…）。 |
| mfg | 生產製造 | 生產與加工流程（machining, assembly, batch, yield, cycle time, fixture, welding, heat treatment, throughput…）。 |
| ship | 出貨與物流 | 包裝、出貨、運輸、報關、貿易條件（shipment, freight, FOB, CIF, customs, packing list, container, consignee, tracking…）。 |
| service | 售後與維修 | 客戶端安裝、保固、故障排除、維修保養、備品（warranty, malfunction, troubleshoot, spare parts, on-site, commissioning, downtime…）。 |
| call | 電話／視訊 | 電話與視訊會議常用說法（hold on, call back, mute, share my screen, connection, extension, voicemail…）。常用字可能不到 150，以實際數量為準。 |
| expo | 展覽與客戶接待 | 參展、攤位、產品展示、接待客戶參訪、名片交換（booth, brochure, demonstration, visitor, exhibit, hospitality, itinerary…）。 |
| plastic | 塑膠與射出成型 | 塑膠材料與射出成型製程、模具、成型不良（resin, mold, injection, shrinkage, gate, runner, cavity, flash, short shot, pellet…）。 |
| elec | 電子電機 | 電機控制、電路、感測器、配線、PLC（voltage, current, circuit, sensor, relay, wiring, grounding, motor, inverter…）。 |
| chem | 化學 | 工廠與材料相關的化學用語（solvent, corrosion, concentration, compound, reaction, coating, oxidation, pH…）。 |
| it | 軟體與 IT | 軟體、資料、網路、系統操作（database, deploy, server, backup, permission, query, interface, version, bug…）。 |
| safety | 安全衛生 | 職業安全衛生、防護具、危害、緊急應變（hazard, protective equipment, lockout, evacuation, injury, ventilation, fire extinguisher…）。 |
| travel | 旅行 | 出差與旅遊：機場、飯店、交通、問路、行程（boarding pass, check-in, reservation, delay, luggage, transfer…）。例句用旅行情境，不需要製造業。 |
| shop | 購物 | 購物、付款、退換貨、尺寸、折扣（receipt, refund, exchange, size, discount, cashier, out of stock…）。例句用生活情境。 |
| food | 餐廳 | 餐廳點餐、訂位、菜單、口味、結帳（reservation, menu, order, spicy, bill, tip, takeaway…）。例句用生活情境。 |
| news | 財經新聞 | 財經新聞與股市常見用語（inflation, interest rate, revenue, profit, stock market, tariff, recession, forecast…）。例句用新聞報導的語氣。 |
| adj | 形容詞 | 工作與日常常用形容詞，特別是描述狀態、品質、程度、評價的字（available, reliable, accurate, sufficient, flexible, obvious…）。 |
| adv | 副詞 | 頻率、程度、時間、態度副詞（approximately, slightly, frequently, immediately, eventually, currently, mostly…）。連接用的副詞（however 等）已在 link，不要重複。 |
| prep | 介係詞 | 介係詞與介係詞片語（in, on, at, by, within, during, throughout, according to, instead of…）。三選一很適合，多利用介係詞之間的差異出題。常用的可能不到 150，以實際數量為準。 |
| phv | 片語動詞 | 工作與日常常用片語動詞（set up, carry out, figure out, look into, follow up, put off, run out of…）。答案是整個片語，干擾項也用片語動詞。 |
| idiom | 慣用片語 | 商務與日常常用的固定說法（in terms of, as a result of, on behalf of, in charge of, ahead of schedule, so far…）。和 link、prep 重複的不要再收。 |
| mat | 材料 | 金屬與其他工程材料、材料性質、熱處理、材質證明（carbon steel, alloy, yield strength, ductile, brittle, fatigue, microstructure, specimen…），也收先進材料（ceramic, silicon carbide, thin film, composite…）。塑膠成型用字已在 plastic。 |
| rd | 研發與專利 | 產品研發、概念設計、模擬、測試驗證、專利與智慧財產（concept, feasibility, simulation, prototype, hypothesis, validate, patent, claim, infringement…）。 |
| semi | 半導體製程 | 晶圓廠前段製程與產業用語（wafer, foundry, fab, node, lithography, photoresist, etching, deposition, doping, cleanroom, yield…）。mask（光罩）、recipe（製程配方）、chip（晶片）這類字在其他主題是別的意思，要拆卡。 |
| pack | 封裝測試 | 半導體後段：切割、黏晶、打線、覆晶、壓模、植球、測試與可靠度（dicing, die attach, wire bonding, flip chip, underfill, molding compound, warpage, burn-in, probe card…）。前段製程用字放 semi。 |
| auto | 精密設備與自動化 | 半導體與精密設備的構造、真空、運動控制、機器人、機器視覺、設備性能（vacuum pump, load lock, servo, linear motor, end effector, machine vision, repeatability, uptime, footprint…）。已在 mech、elec、hyd、mfg 的字不要重複定義。 |
| hr | 職場與人資 | 求職、面試、薪資福利、請假、考核、升遷、離職、教育訓練、同事相處（interview, salary, resign, probation, benefits, overtime, performance review, candidate…）。開會用字在 meeting。 |
| med | 醫療與健康 | 看診、症狀、買藥、受傷、檢查、保險與日常健康（symptom, prescription, fever, clinic, dose, allergy, infection, swelling…）。例句用出差、旅行、日常生活的情境，以病人和家屬會用到的話為主，不要寫用藥劑量建議。 |
| env | 環境與永續 | 溫室氣體盤查、節能、廢棄物、汙染、永續報告與法規（carbon footprint, greenhouse gas, emission, renewable, verification, wastewater, compliance…）。例句用工廠與客戶問卷的情境。職業安全用字在 safety。 |
| home | 居家生活 | 家裡的物品、家事、維修、租屋、鄰居（faucet, laundry, landlord, lease, sink, drawer, chore, appliance…）。例句用生活情境。 |
| mood | 個性與情緒 | 描述心情、個性、人際互動的字（anxious, relieved, embarrassed, stubborn, generous, awkward, get along with…）。例句用生活與同事相處的情境。近義字很多，特別注意答案要唯一。 |
| math | 數學與物理 | 數字、比例、幾何、統計與基礎物理（ratio, fraction, decimal, perpendicular, diameter, average, velocity, friction, density, force…）。例句用看規格、設計計算、量測數據、跟客戶討論數字的情境。 |
| weather | 天氣與自然災害 | 天氣、氣溫、季節、颱風地震等災害與防災（humid, chilly, drizzle, thunderstorm, earthquake, aftershock, flood, landslide, shelter…）。例句用日常聊天、出差、新聞的情境。 |
| world | 國際時事與社會 | 政府、選舉、外交、軍事、法律與社會新聞（government, election, treaty, sanction, ceasefire, refugee, protest, legislation…）。例句用新聞報導的語氣，保持中立，不要寫真實人物、政黨或有立場的說法。財經用字在 news。 |
| car | 汽車與交通 | 汽車構造、開車、機車、路況、停車、租車、修車（engine, tire, brake, windshield, lane, intersection, parking lot, traffic jam…）。搭飛機、住飯店的字在 travel。 |
| sport | 運動與休閒 | 運動、健身、比賽、戶外活動、興趣（workout, hiking, stretch, tournament, score, teammate, camping, hobby…）。例句用生活和跟客戶、同事閒聊的情境。 |
| family | 家庭與親友 | 家人親戚、育兒、人生大事、節日聚會（relative, cousin, sibling, toddler, kindergarten, wedding, anniversary, reunion…）。例句用自我介紹和聊天的情境。家事和家具在 home。 |
| campus | 校園 | 學校、上課、考試、學位、線上課程（campus, semester, tuition, lecture, assignment, enroll, scholarship, thesis…）。 |
| site | 廠房與營建 | 廠房、建築、施工、水電、裝機場地（concrete, foundation, ceiling, plumbing, crane, scaffold, renovation, load-bearing, contractor…）。例句以廠房、設備進場與安裝為主，也收日常房屋裝修。 |
| optic | 光學與雷射 | 光學元件、光的性質、雷射加工、影像量測（lens, wavelength, reflection, refraction, aperture, intensity, polarization, beam splitter, depth of field…）。常用字可能不到 150，以實際數量為準。 |
| film | 影視娛樂 | 電影、影集、音樂、表演、串流（episode, plot, character, director, subtitle, sequel, documentary, concert, genre…）。不要寫真實的作品、人物、台詞或歌詞。 |
| confuse | 易混淆字 | 拼字或意思容易混淆的字組（affect/effect, ensure/insure, loose/lose, advice/advise, principal/principle, lie/lay…）。干擾項優先用同一組的混淆字，這是這個主題的重點。常用的可能不到 150，以實際數量為準。 |
