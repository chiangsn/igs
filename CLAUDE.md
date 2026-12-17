# IGS 課程發展專案（Introduction to Global Studies）

本專案為學院「全球研究導論」(Introduction to Global Studies, IGS) 課程蒐集與發展教材。
多個 Claude Code session 平行工作，各 session 由使用者直接主導，S0 擔任技術顧問與助理。所有 session 開始工作前請先讀本檔與 `REGISTRY.md`。

## Session 分工

| 代號 | 角色 | 工作資料夾 |
|---|---|---|
| S0 | 技術顧問與助理：撰寫 prompt、維護 `CLAUDE.md` 與 `REGISTRY.md`（各 session 由使用者直接主導） | 根目錄 |
| S1、S2… | 主題 session：每個負責一個主題的教材蒐集，啟動 prompt 存在 `prompts/` | `topics/<編號-slug>/` |
| S7 | 外部課程大綱盤點：其他學校、教科書、學會的 Introduction to Global Studies 課程結構 | `syllabi/S7-external/` |
| SY | 課程大綱 session：以 S7 的盤點為基礎，發展本院的課程大綱 | `syllabi/SY-own/` |
| SZ | 視覺化網站 session：build 時讀取 `topics/` 資料，做內部分析網站；專案中唯一負責 git commit/push 的 session（repo：github.com/chiangsn/igs） | `site/` |

**規則：每個 session 只寫自己的資料夾。** 需要改動共用檔（本檔、`REGISTRY.md`）時，回報給 S0 處理。

## 交接制度（依 meta 標準，2026-11-19）

- 狀態摘要：`狀態摘要.md`（S0 維護，給 meta 讀；重要變化時更新）
- Session 登記表：`REGISTRY.md`（代號、角色、工作資料夾、交接檔、狀態；另有「預定議題」清單）
- 決定紀錄：`REGISTRY.md` 的「決策紀錄」一節（本專案不另建 `decisions.md`）
- 啟動交接檔：`prompts/<代號>-<slug>.md`，例如 `prompts/S1-global-env-justice.md`。使用者開新 session 時貼上「請讀 `prompts/<檔名>`，你是 <代號>」。新的交接檔依 meta 範本的八節結構撰寫
- 後續任務檔（給已經存在的 session）：撰寫前先查 `REGISTRY.md`，該 session 的狀態是「進行中」或「已上線」時，就寫成後續任務，不寫成新 session 的啟動交接。
  - 檔名：`prompts/<代號>-<任務>.md`，例如 `prompts/SZ-S2-visualization.md`
  - 開場句：「下一個任務：請讀 `prompts/<檔名>`」
  - 第一節改成「這個任務是什麼」，不重新介紹身分和背景
  - 「開工前先讀」只列這個 session 還沒讀過的新資料，或已經更新過的共用檔
  - 其餘各節（範圍、完成標準、寫在哪裡、規則、回報、時間估計）照八節範本
- 工作回報：每個 session 在自己的工作資料夾維護 `STATUS.md`，**等同 meta 標準的 `REPORT.md`**，每段工作結束時更新。內容要有：做了什麼、怎麼確認是對的（可以重做的檢查）、結論、未解問題、要交給誰或需要使用者決定的事
- meta 交接：根目錄的 `meta-S0_handoff.md`（meta 只新增列，S0 只填「處理狀態」；目前尚未建立）
- RA 準則：根目錄的 `instruction.md`（有 RA 時；目前沒有）
- 檢查等級：視覺化網站第 3 級；主題資料（S1–S4，含 S2 的統計摘要腳本）第 3 級，內容查證照「主題 session 工作守則」；目前沒有第 1、2 級的部分（依 meta 標準第 8 節）。網站若加入登入或學生資料，改為第 1 級；`links.csv` 等編碼結果若要寫進論文，該分析改為第 2 級
- 收工：只有 S0 要收工。使用者在 S0 說「收工」時，S0 先讀有更新的 REPORT，再更新狀態摘要、decisions、待辦，用三行回報。工作 session 不用等收工：每做完一段就自己更新 REPORT.md，不改 S0 的檔案（meta 標準第 9 節，2026-12-10 版）。本專案的 REPORT.md 是各 session 資料夾裡的 `STATUS.md`，decisions 是 `REGISTRY.md` 的決策紀錄

## 主題資料夾的標準輸出（`topics/<編號-slug>/`）

| 檔案 | 內容 |
|---|---|
| `overview.md` | 主題導覽：核心問題、關鍵概念、主要理論/辯論、建議放在課程第幾週、與其他主題的連結 |
| `readings.csv` | 讀物清單（欄位見下方），SZ 會直接讀取 |
| `cases.md` | 教學案例（全球案例＋台灣/亞洲案例），每個附來源 |
| `media.md` | 影片、Podcast、互動資料、地圖等多媒體資源 |
| `activities.md` | 課堂活動、討論題、作業設計 |
| `data/` | 可視覺化的資料（CSV），並在 `data/README.md` 註明來源與欄位 |
| `STATUS.md` | 進度、待辦、尚未查證的項目 |

### `readings.csv` 欄位（UTF-8，第一列為標題）

```
id,title,authors,year,type,language,level,source,url,access,summary,tags
```

- `id`：`<主題編號>-<流水號>`，例如 `S1-012`
- `type`：book / chapter / article / report / news / policy / dataset / other
- `language`：en / zh / other
- `level`：intro（大一可讀）/ intermediate / advanced
- `access`：open（公開取得）/ library（需圖書館）/ paywall
- `summary`：一到兩句中文摘要
- `tags`：以 `;` 分隔的關鍵字

### 時間軸資料（`data/timeline.csv`，有歷史面向的主題適用）

欄位同 S1：`id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources`
- `id`：`<主題編號>-T<流水號>`，例如 `S1-T042`
- `region` 只能用以下固定分類：East Asia / Southeast Asia / South Asia / Middle East & North Africa / Sub-Saharan Africa / Europe / North America / Latin America & Caribbean / Oceania & Pacific / Arctic / Global
- 可在 `linked_ids` 引用其他主題的 id，避免重複蒐集
- `country`：多國時以 `;` 分隔，**受影響地在前，外部的主要行動者（企業母國、援助國、宗主國、出兵國）在後**，例如 Koko 寫 `Nigeria; Italy`。兩方對等時依 `actors` 的順序；國際組織不寫進 `country`，寫在 `actors`。網站依這個順序推導事件內的負擔轉嫁（2026-11-27 新增）
- `type` 只能用：movement / disaster / lawsuit / policy / treaty / conference / publication / war / institution / program / technology / other（後五項為 2026-11-26 新增，SZ 的驗證清單需同步）
- `id` 一旦發出就不重新編號，新增的一律接在檔尾

### 跨國連結（`data/links.csv`）

欄位：`id,from_id,to_id,flow,mechanism,mechanism_2,direction,note_zh,sources`
- 只收跨國的連結：兩個事件在不同國家，或一端是 `Global` 事件。同一國家內的前後發展、兩端都是 Global 的制度沿革、比較案例（彼此沒有流動，只是同類型）、跨主題重複收錄的同一事件，都不收，留在 `linked_ids`
- `flow`（可以填多個，以 `;` 分隔，第一個是主要的流動）：people / capital / technology / material / media / ideas
- `mechanism`（只能填一個）：diffusion / burden_shifting / imposition / template / translation / contestation / evasion / commodity_chain / boomerang / scale_up / colonial / geopolitical / litigation / memory（contestation、evasion 為 2026-11-27 第二版新增，SZ 的驗證清單需同步）
- `mechanism_2`：選填，另一個也成立的機制，最多一個，用同一份清單
- 同國判斷：兩端 `country` 集合完全相同才算同國；例外是兩端都是多國、而且一端是區域條約或機構（見 `link-typology.md` 第 2 節）
- `direction`：forward / mutual（mutual 只用於互相影響）
- 標完後另寫 `data/links-caveats.md`（使用限制說明），格式照 S1
- 定義、判斷原則與例子見根目錄的 `link-typology.md`，標記前必讀

### 歷史分期的寫法（網站會自動解析，格式要一字不差）

- `overview.md` 的分期標題：`### 第一期：<名稱>（<年代說明>）`，依序 第一期、第二期…
- `data/README.md` 要有一行分期分布，期數與標題一致，例如：
  `**分期分布**（依 year_start）：1950 前 11 筆；1950–69 年 21 筆；1970–86 年 44 筆；2010 年後 105 筆。`
  年份寫法只能用「YYYY 前」「YYYY–YY 年」「YYYY 年後」三種

## 主題 session 工作守則（依 S1 經驗訂定）

- **實際搜尋，不憑記憶**：每筆事件和書目都要透過搜尋找到來源，不能只靠模型既有知識再檢查連結是否有效。
- **來源層級**：Wikipedia 只當線索。每筆事件至少要有一個非 Wikipedia 來源（學術出版、官方文件、資料庫、可信新聞），做不到就標「待查證」。
- **可重做的查證**：期刊論文用 Crossref 比對 DOI，英文書用 Open Library 或 WorldCat 比對，網址用 HTTP 請求確認。中文書可以用書店產品頁（三民、博客來）核對，書名、作者、出版社、ISBN 都相符才算通過；日文書可以用國立國會圖書館（NDL）或 CiNii 核對。在 `STATUS.md` 寫清楚用了什麼方法、查了幾筆、結果如何。
- **中文與台灣文獻**：線上無法核對的中文書目，列在 `STATUS.md` 的「需人工核對（國圖／華藝）」清單，不要放進 `readings.csv`。
- **跨主題連結**：可以在 `linked_ids` 引用已存在的其他主題 id（例如 `S1-T042`）。其他主題還沒有資料時，把建議的連結寫在 `STATUS.md`。
- **不做 git**：只寫檔案，commit 和 push 由 SZ 負責。

## 共通原則

- **查證**：每筆資料都要有可追溯來源（URL、DOI 或完整書目）。不確定的標記為「待查證」，不可編造書目。
- **語言**：說明文字用繁體中文；書名、篇名保留原文。
- **對象**：大學部一年級導論課，優先選可讀性高、公開取得、近十年的材料，經典文本另外標註。
- **觀點多元**：兼顧全球南方、亞洲與台灣視角，不只收錄英美文獻。
- **著作權**：只存書目、摘要與連結，不下載或轉貼受版權保護的全文。
