# 補字說明（一次性工作）

有些主題不另開單元，缺的字補進現有的主題。先讀 `docs/content-prompt.md` 的「品質規則」和 `src/words/README.txt`，再照下表補字。

| 補進 | 主題範圍 | 建議的字 |
|---|---|---|
| elec | 電路板與電子組裝 | pad、inductor、surface mount、trace（走線）、via（導通孔）、through-hole、solder paste、solder joint、pick and place、silkscreen、gerber file、rework |
| mat | 半導體與先進材料 | silicon carbide、ceramic、thin film 等多數已有；檢查還缺哪些，例如 alumina、aluminum nitride、diamond、carbon fiber、glass fiber、dielectric、thermal expansion |
| it | AI 與科技 | data center、neural network、inference、large language model、chatbot、computing power、privacy、encryption、smartphone、streaming、drone、autonomous |
| news | 科技產業、財務與會計 | accelerator、venture capital、ecosystem、export control；depreciation、ledger、reimbursement、gross margin、balance sheet、withholding、accounts payable、accounts receivable、fiscal year |
| buy | 法律與合約 | arbitration、jurisdiction、indemnify、breach、clause、liability、terminate、dispute、confidential、amendment、force majeure |
| meeting | 專案管理 | dependency、kickoff、resource、contingency、critical path、milestone、scope、deliverable、stakeholder、bottleneck、allocate |

## 做法
1. 表裡的字只是起點：先查 `src/words/` 哪些已經有了，再想想每個範圍還缺哪些常用字，每個範圍補 10–30 張新卡。寧缺勿濫，太冷門的不收。
2. 已經有的字照品質規則第 8 點處理：第 5 欄沒有這個主題代號就加上，並在那張卡最後面補 3–4 句這個範圍的句子。例如 reflow、stencil、flux 已經在 pack，要加上 elec 代號並補電路板組裝的句子。
3. 新卡寫在「補進」那個主題的檔案裡，每張 6 句以上。意思和現有卡片不同的要拆卡（例如 trace 的「追溯」和「走線」）。
4. 干擾項要和答案同類、乍看有可能，答案只能有一個。
5. 每完成一個範圍就執行 build.py、提交並推送一次。不能有錯誤，也不能有 ⚠。

## 完成後回報
每個範圍新增幾張卡、幾張既有卡補了句子、比較沒把握的題目。
