# S6 GenAI 產業鏈：工作回報（STATUS / REPORT）

最後更新：2026-12-17（第八輪：學術史完成；查證腳本與紀錄搬入 `verification/`）

> 本輪之前的研究計畫、產業地圖（13 層約 70 個子產業）、可取得性盤點表與使用者的決定，見文末「附錄 A」。各組的蒐集紀錄（被擋網址、未收錄項目、轉引數字）見「附錄 B」。

---

## 第八輪：學術史（2026-12-17）

### 1. 做了什麼

- 新增 `historiography.md`：交接檔列的六個理論傳統（全球商品鏈與全球價值鏈、生態不平等交換、AI 的物質性、資料殖民主義與平台資本主義、數位勞動研究、科技政治與地緣經濟），每個傳統寫代表作、看見的、忽略的，前面一張總覽表，後面是各傳統之間的空白與尚待補充。
- 依使用者「不要太學術」的方向，不做完整文獻回顧；「看見／忽略」根據 `readings.csv` 的摘要與 timeline 事件歸納。

### 2. 怎麼確認是對的

- 腳本檢查：引用的讀物 id（S6、S1、S3）、其他主題事件 id、S6 事件編號全部存在。
- 對讀物的描述對照 `readings.csv` 的摘要；對事件的描述對照事件名稱與 outcome。修正一處交叉引用（案例 10 在 `cases.md`，不在 `activities.md`）。

### 3. 未解問題

- 生態不平等交換沒有直接處理 AI 的讀物，引用 S1 的 S1-023、S1-024。
- 中文、日文、韓文的學術研究沒有系統蒐集，中文讀物以產業史與報導為主。

### 4. 要交給誰

- 給 S0：S6 狀態可更新為「八輪完成，標準輸出都已建立：306 事件、80 筆讀物、15 個案例、7 個活動、32 個概念、11 份區域報告、42 條跨國連結、學術史」。
- 給 SZ：`historiography.md` 可以接上網站。

---

## 第七輪：讀物清單（2026-12-17）

### 1. 做了什麼

- 新增 `readings.csv`：80 筆（S6-001–S6-080），依 tags 第一個標籤（產業鏈的層）再依年份排序。
  - 類型：書 33、報告 20、論文 15、新聞與專題 11、其他 1（Anatomy of an AI System 網站）。
  - 語言：英文 64、中文 16（中文書 9、中文報導 7）。
  - 程度：intro 38、intermediate 30、advanced 12；取得：open 42、library 35、paywall 3。
  - 層：labor 15、models 11、chips 10、materials 10、energy 8、datacenter 6、data 5、governance 5、waste 4、consumer 4、capital 2；`equipment` 與 `hardware` 沒有以它們為第一標籤的讀物。
- 包括 `concepts.csv` 各概念的起源著作、timeline 引用的主要報告（IEA、LBNL、Global E-waste Monitor、IMF、Fairwork、ITU、GSMA、BAN、Global Witness 等），以及大一可讀的非虛構書與調查報導。
- 兩個子代理分工核對：書籍組（英文 24、中文 9）、報告與文章組（47 筆）。摘要依實際打開的摘要、書介或報告頁撰寫。

### 2. 怎麼確認是對的

- 期刊與會議論文用 Crossref 比對 DOI，預印本用 arXiv API；報告打開官方頁核對標題、日期、發布機構；中文書用三民或博客來核對書名、作者、出版社、ISBN；中文報導打開網頁核對標題、作者、日期。各筆的核對方法記在`verification/round7_readings/` 的 `readings_books_notes.md`、`readings_papers_notes.md`。
- **Open Library 在整段工作期間連線逾時**（合併時再測一次仍逾時），英文書沒有照守則用 Open Library 或 WorldCat 核對，改用 Crossref（有 DOI 的學術書）、出版社頁、Publishers Weekly、博客來外文書頁、機構頁，每筆至少打開一頁核對書名、作者、出版社、年份。之後可以等 Open Library 恢復再補一輪。
- 合併後腳本檢查：12 欄都有值，`type`、`language`、`level`、`access` 都是合法值，tags 第一個都是 13 層之一，沒有重複標題。
- 網址：80 個中 52 個 HTTP 200；28 個不是 200，都是網站擋自動請求或逾時（博客來 11、DOI 轉址 9、IMF、GSMA、SIA、Microsoft、Stanford HAI、Penguin Random House、Econlib）。被擋的 DOI 另用 Crossref API 確認標題與年份相符。
- 線索與查到的不同時照查到的寫：Global Witness 的緬甸報告是 2022 年（不是 2024）；IMF WP/25/43 的實際標題與作者（Cucio & Hennig）；Casilli 收英譯本 *Waiting for Robots*（2025）；*Atlas of AI* 的中譯本書名是《人工智慧最後的祕密》（臉譜，2022）。

### 3. 未解問題

- 需人工核對（國圖／華藝）：《矽說台灣》（天下文化，2022），三民頁面的 ISBN 欄是 EAN 條碼、博客來被擋，沒放進 `readings.csv`。
- Mozilla Foundation 2024 的 Common Crawl 報告（*Training Data for the Price of a Sandwich*）網站切斷自動連線，無法核對，改收同作者同研究的 FAccT 2024 論文；報告頁要請使用者手動確認。
- 沒收：Kara《鈷藍》（台灣無繁體版，只有簡體《血鈷》）、端傳媒 2018 年標註報導（太舊）、Sixth Tone 報導（無作者與日期）、天下雜誌的企業供稿。
- 版本與年份：*The Costs of Connection* 填印刷版 2019（Crossref 電子版 2020）；*The Rare Metals War* 填 2024 增訂版；*AI Superpowers* 的摘要依書評頁寫。
- 中文比例 20%（16/80）；`readings.csv` 至少 15% 中文的規定已取消，這裡只記錄。

### 4. 要交給誰

- 給 S0：S6 狀態可更新為「七輪完成：306 事件、80 筆讀物、15 個案例、7 個活動、32 個概念、11 份區域報告、42 條跨國連結」。尚未做的只剩 `historiography.md`。
- 給 SZ：`readings.csv` 可以接上網站；區域報告目前沒有「重要文獻」一節。

---

## 第六輪：區域報告與跨國連結（2026-12-17）

### 1. 做了什麼

- `regions/`：11 個區域各一份（北美、東亞、東南亞、南亞、大洋洲與太平洋、北極、歐洲、中東與北非、撒哈拉以南非洲、拉丁美洲與加勒比海、全球），格式照 S3、S5。每份有「在鏈上的位置」「主要主題」「概念框架」「跨區連結」四節，文末的事件表由 `timeline.csv` 自動產生。台灣寫在東亞報告的第二段。敘事由兩個子代理只根據事件 outcome 撰寫，沒有上網。
- `data/links.csv`：40 條跨國連結（S6-L001–L040）；`data/links-caveats.md`：使用限制。候選取自 `linked_ids`，兩個子代理各判斷一半，依 `link-typology.md` 標記。
- `data/README.md` 加上連結與區域報告的說明。

### 2. 怎麼確認是對的

- 區域報告：腳本抽出每份報告的所有數字，比對全部事件的 outcome，11 份都沒有找不到的數字；引用的事件編號都存在。
- 連結：腳本檢查 `from_id`、`to_id` 都存在，`flow`、`mechanism`、`mechanism_2`、`direction` 都是合法值，兩端 `country` 集合都不相同，`sources` 不是空的。來源網址 54 個，46 個 HTTP 200，8 個 403（網站擋自動請求）。
- 合併時統一兩組的判斷：
  - 兩組對「實質上的國內發展」寬嚴不同。A 組不收只因一端多寫外國行動者的事件對，B 組依規則收了 2 條（S6-T149 → S6-T152、S6-T169 → S6-T245）。我採 A 組的做法，拿掉這 2 條，並寫進 `links-caveats.md`。
  - 規避美國單邊管制的兩條走私連結改為 `mechanism` = `geopolitical`、`mechanism_2` = `evasion`（指南的 evasion 指全球規範）。
- 撰寫區域報告時發現 timeline 兩筆盧比換算錯誤，已改：S6-T246「7,280 crore」是 728 億盧比（原寫 7,280 億），S6-T254「250 crore」是 25 億盧比（原寫 250 億）。

### 3. 結論

- 126 組候選收 40 條：`commodity_chain` 15、`geopolitical` 12、`diffusion` 4，其餘各 1–2 條；17 條含 `material`；21 條連到 S1 或 S3 的事件。
- 區域報告呈現的分工：北美掌握設計、資本、模型與雲端；東亞（含台灣）是製造與組裝核心；東南亞承接轉運、資料中心外溢與電子廢棄物；南方各區域在礦產、標註與審核勞動、在地語言模型上與鏈相連。

### 4. 未解問題

- 4 條連結標「待查證」（S6-L001、L016、L029、L040），細節見 `links-caveats.md` 第 5 節。
- 「實質上的國內發展不收」比 `link-typology.md`「集合不同即算跨國」嚴格，是本主題的決定，需要使用者確認；若要照指南放寬，可把 S6-T149 → S6-T152 等邊界案例加回。
- S1-T034（鋰三角）與 S6-T264（NovaAndino Litio）內容部分重疊，判為相關而非同一事件。
- 兩組的不收清單在 `verification/round6_links_regions/links_a_rejected.md`、`links_b_rejected.md`。

**補充（同日）**：使用者決定照指南（`country` 集合不同即算跨國），把 S6-T149 → S6-T152、S6-T169 → S6-T245 加回，接在檔尾為 S6-L041、L042，現共 42 條；`links-caveats.md`、`data/README.md` 已同步。A 組不收清單中以「流動只在一國之內」為理由之一的候選，尚未依指南重新判斷。

### 5. 要交給誰

- 給 S0：S6 狀態可更新為「六輪完成：306 事件、15 個案例、7 個活動、32 個概念、11 份區域報告、42 條跨國連結」。
- 給 SZ：S6 的 `regions/`、`data/links.csv`、`data/links-caveats.md` 可以接上網站；S6 不做事件內的負擔轉嫁推導（除非之後另行決定）。

---

## 第五輪：概念表（2026-12-17）

### 1. 做了什麼

- 新增 `data/concepts.csv`：32 個概念，欄位照 S3／S4（`concept,origin_region,year,key_authors,definition_zh`），另加 `layer`（對應 13 層）、`timeline_ids`（說明概念的 S6 事件）、`sources`（起源出處）。欄位說明寫在 `data/README.md`。
- 概念分布在 13 層中的 12 層（設備層沒有單獨的概念，由 Weaponized interdependence 涵蓋）。學術概念（如 Ghost work、Data colonialism、Weaponized interdependence）和產業、政策用語（如 Hyperscaler、Open weights、Foreign direct product rule）都有，照「不要太學術」的方向，定義著重在怎麼用來理解產業鏈。

### 2. 怎麼確認是對的

- 定義中提到的事實都對照 `timeline.csv` 的事件內容；依事件修正三處：巴塞爾公約修正案年份與內容、TDM 例外的退出機制、雲端三強市占。
- 起源書目：子代理逐項核對 25 個有提出者的概念（Crossref、Open Library、arXiv API、Federal Register API、官方網頁，網頁搜尋 13 次）。22 項作者與年份正確；修正 3 項：
  - Sovereign AI：Nvidia 2023 年 11 月財報電話會議已使用這個詞，年份改 2023；最早由誰使用待查證。黃仁勳 2024 年 2 月在 World Governments Summit 公開倡議。
  - Data colonialism：論文 2018 年線上首刊、2019 年收入期刊，在定義中註明。
  - Digital divide：NTIA 1995 年報告全文沒有這個詞，年份改為首次用於報告標題的 1998 年。
  - 另外 Commercial content moderation 的年份改為 Roberts 2014 年博士論文（目前可查最早的用例）。
- 為了不寫進未核對的說法，刪改三句：Atlas of AI 的「榨取產業」說法改為書的副標題用語、刪掉全球價值鏈「源自商品鏈研究」、新榨取主義改為較一般的定義。
- 腳本檢查：`origin_region` 都在 11 個固定區域內、`layer` 都在 13 個值內、`timeline_ids` 全部存在。
- 網址：34 個出處中 22 個 HTTP 200；DOI 三個回 403（出版社擋自動請求），已用 Crossref API 確認標題相符；EUR-Lex 回 202、伊利諾大學典藏與 Statistics Canada 回 403；Open Library 8 個在檢查時連線逾時，沒有重試（子代理稍早已用 Open Library 核對過書名與作者）。

### 3. 未解問題

- Sovereign AI 最早的使用者待查證。
- 幾處頁碼未核對：Rubin 1993（461–468 或 462–468）、Mahdavy 1970 章節起始頁（428 或 443）、Gudynas 2009 是否收在 *Extractivismo, política y sociedad*（187–225 頁）。目前 `concepts.csv` 不含頁碼，不影響內容。
- 核對紀錄在 `verification/round5_concepts/concepts_verify.md`。

### 4. 要交給誰

- 給 S0：S6 狀態可更新為「五輪完成：306 事件、15 個案例、7 個活動、32 個概念」。
- 給 SZ：S6 的 `concepts.csv` 比 S3 多了 `layer`、`timeline_ids` 兩欄（S4 也有 `timeline_ids`）。

---

## 第四輪：案例與活動（2026-12-17）

### 1. 做了什麼

- `cases.md`：15 個教學案例，依產業鏈由上游排到下游，涵蓋 13 層中除了資本（`capital`）以外的 12 層與各區域（北美、東亞含台灣與日本、東南亞、拉美、撒哈拉以南非洲、中東北非、加勒比海）。每個案例有：涉及的層、地點、事件編號、發生什麼、看見什麼（利益與負擔）、兩題討論、來源網址。
- `activities.md`：7 個課堂活動（產業鏈拼圖、利益與負擔分配表、柔佛資料中心公聽會角色扮演、出口管制談判、來源比較、訓練資料從哪裡來、標註體驗）、10 題討論題、4 份作業（追蹤一條鏈、在地連結調查、用 timeline 畫地圖、政策備忘錄）。
- 依使用者「不要太學術」的方向，活動以操作和討論為主，沒有指定理論讀物。

### 2. 怎麼確認是對的

- 案例裡的事實與數字都取自 `data/timeline.csv` 已查證事件的 outcome，沒有另外上網加入新的事實。
- 腳本檢查：`cases.md` 引用的 58 個、`activities.md` 引用的 14 個事件編號（S6、S1、S3）都存在；`cases.md` 的 38 個來源網址都在 timeline 的 `sources` 欄中。
- 逐一對照事件 outcome 重讀案例敘述，修正兩處：案例 2 改寫清楚 2025 年 11 月暫停的是 10 月的擴大管制、4 月的許可制仍在；案例 5 寫明馬來西亞許可制的日期（2025 年 7 月 14 日）。

### 3. 結論

- 案例與活動可以直接用於導論課；所有事實都能追溯到 timeline 的事件與來源。

### 4. 未解問題

- 案例 2 引用的 S6-T211 仍有一句待查證（學者對 2010 年事件性質的爭論），案例中改寫成討論題，請學生判斷。
- 活動 7（標註體驗）只能用無害的素材，已在活動說明中註明。

### 5. 要交給誰，或需要使用者決定的事

- 給 S0：S6 狀態可更新為「四輪完成：306 事件、15 個案例、7 個活動與 4 份作業」。
- 尚未做：無（`readings.csv` 第七輪、`historiography.md` 第八輪完成）。`regions/`、`data/links.csv` 已在第六輪完成。

---

## 第三輪：補地理缺口（2026-12-17）

### 1. 做了什麼

- 依使用者指示補地理缺口，分四組平行蒐集（子代理）：南亞與大洋洲、拉美與北極、中東北非、撒哈拉以南非洲。這一輪的規則比第一輪嚴格：每個來源都要打開全文，outcome 裡每個數字和日期都要在全文中找得到；找不到可開的來源就不收，不用「待查證」湊數。
- 新增 63 筆事件，接在檔尾：S6-T244–T306（南亞 11、大洋洲 8、拉美 13、北極 3、中東北非 12、撒哈拉以南非洲 16），分散在 13 層。每筆在 `overview.md` 對應子產業段落的「區域補充（2026-12-17 第三輪）」加一兩句，句尾注明事件編號。
- 更新 `data/README.md` 與 `overview.md` 開頭的筆數。

**區域分布（前 → 後）**：南亞 5 → 16、拉美 7 → 20、中東北非 8 → 20、撒哈拉以南非洲 10 → 26、大洋洲 0 → 8、北極 0 → 3。北美 71、東亞 56 不變。

### 2. 怎麼確認是對的

- 格式檢查：306 筆全部通過；`linked_ids` 全部指向存在的事件。
- 重複檢查：用英文名稱關鍵詞比對新舊事件，配對到的 21 組逐一看過，都是相關但不同的事件（例如 Equiano 與 2Africa 海纜），沒有重複。
- 全文自動比對（同第二輪的腳本）：63 筆新事件中 52 筆自動通過；其餘 11 筆人工看過全文。多數是格式或語言差異（「7 thousand 280 crore」、葡萄牙文「US$ 465 milhões」、西班牙文千位點號），數字都在原文；S6-T268、T274、T276、T306 另請一個子代理打開全文複核。
- `overview.md` 的 63 句區域補充：54 句帶數字，43 句自動通過，其餘 11 句人工看過原文，都找得到；兩句補上原本漏列的支持網址（Iluka 的西澳政府公告、印度 GPU 補貼的 Elets 報導）。
- 複核後的修正：
  - S6-T268 巴西 AI 法案：文字探勘例外的對象改照原文（研究、新聞、博物館、檔案館、圖書館與教育機構，非商業目的）；「拉美第一個這類法案」找不到來源，改為待查證。
  - S6-T274 安圭拉 .ai：「IMF 提醒不一定持久」原文沒有，改為原文的意思（政府預期熱潮退後占比回穩在約 15%，IMF 建議把這筆一次性收入用於減債）。
  - S6-T306 GSMA：「剛果」改為「剛果民主共和國」、「3G 手機」改為「3G 智慧型手機」。

### 3. 結論

- 每個區域都至少有 3 筆；南亞、拉美、中東北非、撒哈拉以南非洲都在 16 筆以上。北美與東亞仍最多，這反映產業實際的集中程度，也反映英文與中文來源比較多。
- 新增的事件讓一些模式更清楚：關鍵礦產從中國以外的地方找替代（巴西、格陵蘭、納米比亞、沙烏地、澳洲），而且多半靠美國或本國政府的融資；資料中心和算力往南方國家擴張（Cassava 在南非、阿根廷的 Stargate、摩洛哥 Dakhla）；南方國家以在地語言模型和主權 AI 回應（Latam-GPT、N-ATLaS、Fanar）。

### 4. 未解問題與要注意的

- **關聯較弱的事件**：S6-T250 孟加拉斷網（講的是線上接案勞動整體）、S6-T251 斯里蘭卡《網路安全法》、S6-T252 尼泊爾封鎖平台，和 AI 的關係間接，是原本的線索查不到來源後換上的。使用時要說明，或下一輪換掉。
- **來源層級**：S6-T290 伊朗那筆唯一可開的來源是轉述 CNBC 與 FT 的報導；摩洛哥內容審核員那筆是摩洛哥媒體轉述 Business Insider。南亞與大洋洲有 8 筆只有一個來源（都不是 Wikipedia）。
- **網頁內的指示文字**：非洲組引用的一個 Yahoo Finance 頁面裡夾有要求「用特定格式回應」的文字；子代理沒有照做，只採用文章裡的事實。
- **冰島歸在 Arctic**：比照 S1 把挪威 Alta（S1-T216）歸在 Arctic。若要嚴格以北極圈為界，可改成 Europe。
- **被擋的來源與沒收的線索**：各組 notes 在 `verification/round3_regions/r1_notes.md`–`r4_notes.md`，例如印度資料中心用水、澳洲新聞媒體議價法、馬拉威與馬達加斯加的礦產、ENEC 與微軟的核能合作。

### 5. 要交給誰，或需要使用者決定的事

- 給 S0：S6 狀態可更新為「三輪完成：306 事件，涵蓋 13 層與 11 個區域；部分句子待查證的事件 22 筆」。
- 需要使用者決定：（已由第四輪處理：使用者選擇補案例與活動）

---

## 第二輪：補查證（2026-12-17）

### 1. 做了什麼

- **全文抓取與自動比對**：把 `timeline.csv` 和 `overview.md` 引用的所有網址抓下全文（最後一次 537 個網址，477 個可讀；PDF 用 pdftotext 轉文字），用腳本逐筆比對：事件 outcome 裡的數字（含億、兆、萬、% 的換算）和英文名稱的關鍵詞是否出現在來源全文；`overview.md` 每個帶網址的句子，數字是否出現在該網址的全文。腳本在 `verification/scripts/`（`fetchall.py`、`extract.py`、`match.py`、`ovcheck.py`），各組核對結果 `v*_verdicts.jsonl`、`v4*_overview.jsonl` 在 `verification/round2_verify/`（2026-12-17 依使用者指示從暫存資料夾搬入）；抓下的全文快取有版權，沒有搬入，重跑比對需要先重新抓取。
- **人工核對**（四個子代理，逐筆打開來源）：
  - 事件：自動比對沒通過、來源抓不到、或原本標待查證的共 78 筆。結果：確認 17 筆、修正 61 筆（日期、數字口徑、單位、出處；刪掉來源不支持的句子；換掉失效或內容不符的網址）。
  - `overview.md`：標「轉引」「待查證」的 12 處，加上自動比對沒通過或抓不到的 44 句與另外 1 句，共 57 處。結果：確認 24、修正 29、無法確認 4。
  - 被擋的網址用網路封存版核對；沒有處理任何登入、驗證碼或付費牆。
- **套用**：修正全部寫回 `data/timeline.csv` 和 `overview.md`（套用前的版本留在 `verification/before/timeline_before_verify.csv`、`overview_before_verify.md`）。`overview.md` 裡「見 notes」改為「見 STATUS.md 附錄 B」。

**幾個比較重要的更正**（完整清單在 `verification/round2_verify/` 的 `v1–v3_verdicts.jsonl`、`v4_overview.jsonl`、`v4b_overview.jsonl`）：
- S6-T003 印尼錫礦環境損害：「2,710 兆」是單位錯誤，應為 271 兆印尼盾（約 170 億美元）。
- S6-T142 Nvidia 與 Anna's Archive：起訴書是 2025 年 12 月提出，2026 年 1 月才被報導，`year_start` 改為 2025。
- S6-T211 2010 中日稀土：出貨中斷超過兩個月（首批貨物 11 月 29 日才到日本），不是「9 月底恢復」。
- S6-T014 味之素 ABF：積水化學市佔是「低個位數」，漲價是 2026 年 5 月通知的約 30%。
- S6-T217 東京威力科創 46.9%：是 2024 會計年度第三季（2023 年 10–12 月），不是日曆年 2024。
- S6-T089／`overview.md` 雲端業者資本支出：刪除無法核對的 eMarketer 數字，改列 2024 年實際約 2,460 億美元、2025 年預估等可核對的數字。
- `overview.md`：鍺的中國占比改為約 60%（原寫 67% 找不到出處）；日月光市佔改用 TrendForce 前十大封測排名；AI 伺服器出貨改寫為由總出貨 × AI 占比推算；Meta 與 Blue Owl 債券改為約 270 億美元；微軟 2024 財年資本支出並列官方 445 億（不含融資租賃）與 557 億（待查證）。

### 2. 怎麼確認是對的

- 格式檢查（`validate.py`）：243 筆全部通過。
- 重跑自動比對（套用修正後）：事件 205 筆自動通過，其餘 38 筆全部在人工核對的 78 筆之內；`overview.md` 169 個帶網址的數字句子，135 句自動通過，其餘 34 句全部在人工核對的 57 處之內。
- 換句話說，**每一筆事件、`overview.md` 每一個附網址的數字，都至少經過一次全文自動比對或人工打開核對**。

### 3. 結論

- 第一輪「只依搜尋摘要核對」的缺口已補上。
- 人工核對的 78 筆中有 61 筆需要修正，多數是口徑、日期、出處層級的問題，少數是錯誤（例如單位）或沒有來源支持的句子（已刪除或標待查證）。
- 仍有部分句子標「（待查證）」：事件 21 筆、`overview.md` 9 處，原因都是原始來源被擋（403、付費牆）且找不到可開的替代來源。

### 4. 未解問題

**事件中仍待查證的部分**（只有句中標記的那一部分，其餘已核對）：
- S6-T017 上海微電子 28 奈米曝光機的交付狀況
- S6-T020 中芯、長江存儲採用國產設備的說法
- S6-T021 ASML 約 5,000 家供應商
- S6-T029 台積電亞利桑那良率與台灣相當
- S6-T041 日月光的全球市佔數字
- S6-T048 「台灣生產全球 83% 伺服器」的說法
- S6-T050 中際旭創泰國設廠、中國廠商市佔
- S6-T053 台達在泰國新建四座廠
- S6-T062 克雷塔羅約 120 億美元投資與免除環評
- S6-T065 高壓斷路器交期約 151 週
- S6-T066 維吉尼亞空污許可 177 張；2023 年放寬案的後續
- S6-T081 Meta Hyperion 的輸電線、5GW、電費由居民承擔的疑慮
- S6-T102 ImageNet 1.6 億張候選圖片與 1,400 萬張
- S6-T155 Data Workers' Inquiry 的啟動年份
- S6-T175 ASML 出資約 13 億歐元
- S6-T180 2023 年天璣 9300 的部分
- S6-T197 ITRenew 全額估值 9.25 億美元
- S6-T211 學者對 2010 年事件性質的爭論
- S6-T213 氟化聚醯亞胺約 94% 自日本進口
- S6-T214 印度加入礦產安全夥伴關係
- S6-T233 Omdia 的 EDA 市佔 78%

**`overview.md` 中仍待查證或無法確認的**：新疆多晶矽 45%、Omdia EDA 78%／6%、光模組 23.4% 與「旭創占 Nvidia 採購過半」、ASML 年報中蔡司限制出貨的原文、微軟 2024 財年 557 億、鴻海瓜達拉哈拉 9 億美元、商務部晶片許可中「阿聯對美等額投資」、ASML 約 5,000 家供應商等（全文搜尋「待查證」可找到）。

**手動下載清單**：沒有新增（見第一輪第 4 節）。

### 5. 要交給誰，或需要使用者決定的事

- 給 S0：S6 狀態可更新為「第一輪產業全貌與補查證完成：243 事件，部分句子待查證的事件 21 筆」。
- 需要使用者決定：（已由第三輪處理：使用者選擇補地理缺口）

---

# 第一輪回報（產業全貌，2026-12-17；其中待查證清單與查證限制已由第二輪更新）

## 1. 做了什麼（第一輪）

- 依附錄 A 的 13 層產業地圖分四組平行蒐集（子代理）：第 1 組 A–C（礦產、設備、晶片）、第 2 組 D–G（硬體、資料中心、能源、資本）、第 3 組 H–I（訓練資料、勞動）、第 4 組 J–M（模型、消費、廢棄、治理）。由 S6 合併、去重、編號與查核。
- 產出：
  - `data/timeline.csv`：243 筆事件（合併前 247 筆，刪除 4 筆跨組重複：沙烏地 Humain、SEA-LION、InkubaLM、TAIDE，來源併入保留的那筆）。
  - `overview.md`：開頭是全鏈導覽（13 層一覽、貫穿各層的模式、和 S1、S3 的分界），之後每層、每個子產業一段（共 67 段），數字附資料年份與出處網址。
  - `media.md`：每層 2–5 個多媒體或互動資源。
  - `data/README.md`：欄位、標籤、各層與區域分布、來源。
- 「到海外收購舊書」：收進 S6-T119（Anthropic「巴拿馬計畫」向美國 Better World Books、英國 World of Books 等二手書商成批購書拆裝掃描）與 S6-T141（2026 年書目資料仲介替 AI 實驗室匿名大量收購 2022 年以前出版的舊書），以及相關的 Bartz 判決、和解、Google 圖書案前史。
- 沒做：`cases.md`、`activities.md`、`data/concepts.csv`、`readings.csv`、`historiography.md`、`regions/`、`data/links.csv`。學術型項目依使用者決定延後；其餘留到下一輪。

## 2. 怎麼確認是對的

- **格式**：腳本檢查每列 14 欄、`region`／`type` 在固定清單內、`issue` 第一標籤在 13 個之內、年份與座標是數字、每筆至少一個非 Wikipedia 來源。結果：243 筆全部通過，只有 S6-T102（ImageNet）只有 Wikipedia 來源，已標待查證。
- **linked_ids**：腳本確認全部指向存在的事件（S1、S3、S6）。
- **來源網址**：用 curl 逐一請求全部 454 個來源網址（2026-12-17）。
  - 第 1、2 組（293 個）：233 個正常，46 個 403（多為擋自動請求，例如 Bloomberg、SEC、ASML），3 個 429（流量限制），3 個 404、1 個 400、7 個逾時或沒有回應。
  - 第 3 組：83 個正常、1 個 403。
  - 第 4 組：71 個正常、3 個 403、3 個逾時（都是中國網信辦網站）。
  - 404 的有：S6-T009（Spruce Pine 的兩個 ABC 新聞網址，網路封存也沒有快照；另一個來源 Axios 對 curl 回 403，要用瀏覽器補核，列入待補）、S6-T039（nippon.com 一個網址，該筆另有 TrendForce 來源）。
- **內容抽查**：挑 10 筆最新、最容易出錯的事件，抓來源頁比對關鍵字。S6-T013（2026 年伊朗攻擊卡達 Ras Laffan 致氦氣斷供）、S6-T022（MKS 檳城廠）、S6-T042（美光廣島擴建）、S6-T060（司法部守門人行動）、S6-T119（巴拿馬計畫）、S6-T141（舊書仲介）、S6-T144（Anthropic 蒸餾報告）、S6-T185（ChatGPT 週活躍 8 億）的關鍵事實都在來源頁找到；S6-T208（Cyclic Materials）來源頁確認存在，但年處理 2.5 萬噸這個數字沒有在抓到的頁面中找到，待補核。
- **查證上的限制**：四組共用的搜尋額度中途用完。第 1 組只有約 25 個來源是直接打開全文核對，其餘依搜尋結果的摘要；第 2 組大多數也是依摘要。這部分只做了上面的網址檢查和抽查，下一輪要補全文核對。

## 3. 結論

- 13 層都有內容，每個子產業至少 2 筆事件。訓練資料（`data`）最多 45 筆，設備（`equipment`）最少 8 筆。
- 地理偏重北美（71）和東亞（56）；南亞 5、拉美 7、中東北非 8、非洲 10，大洋洲和北極 0。
- 貫穿各層的模式見 `overview.md` 開頭：集中與瓶頸、價值和負擔分開落地、武器化與反制、資料也是原物料、在地語言與主權 AI。

## 4. 未解問題

**待查證的 19 筆**（outcome 結尾標「（待查證）」）：
- S6-T014 AI 需求造成味之素 ABF 載板材料短缺與漲價
- S6-T017 上海微電子列入美國實體清單與 28 奈米曝光機計畫
- S6-T041 日月光收購亞德諾檳城廠
- S6-T049 美超微馬來西亞柔佛廠
- S6-T050 中際旭創 800G 光模組與泰國設廠
- S6-T064 東數西算工程
- S6-T075 柔佛 Gelang Patah 居民抗議資料中心
- S6-T091 CoreWeave 75 億美元債務融資
- S6-T102 ImageNet 以群眾外包標註建立評測基準
- S6-T103 歐盟數位單一市場著作權指令的文字與資料探勘例外
- S6-T104 Masakhane 非洲語言自然語言處理社群
- S6-T121 印度 ANI 訴 OpenAI 案
- S6-T122 日本著作權法第 30 條之 4 與「AI 與著作權的思考方式」(Japan Copyright Act Article 30-4 and General Understanding on AI and Copyright)
- S6-T125 美國電玩配音員罷工爭取 AI 保障
- S6-T142 Nvidia 被控接洽影子圖書館 Anna's Archive
- S6-T155 資料工作者調查計畫
- S6-T156 Remotasks 突然退出肯亞等國
- S6-T171 日本經產省 GENIAC 生成式 AI 加速計畫
- S6-T214 礦產安全夥伴關係

**另外要補的**：
- 第 1、2 組只依搜尋摘要核對的來源要補全文核對（清單見附錄 B 第 1、2 組的「查證方式說明」）。
- `overview.md` 中標「轉引」的數字要找原始出處（附錄 B 各組列表），例如剛果鈷約 76%、鎵 99%、EDA 市佔。
- S6-T208 的年處理量數字。
- S6-T009 的來源（兩個 ABC 網址已失效，Axios 要用瀏覽器補核或另找來源）。
- 地理缺口：南亞、拉美、中東北非、非洲、大洋洲。
- 因額度用完而沒收的項目（附錄 B），例如 AirTrunk 收購案、韓國半導體方案、法國主權 AI、Axel Springer 授權、菲律賓 Remotasks。

**需人工核對（國圖／華藝）**：尚無。

**手動下載清單**：
| 網址 | 原因 |
|---|---|
| https://eta-publications.lbl.gov/sites/default/files/2024-12/lbnl-2024-united-states-data-center-energy-usage-report.pdf | 驗證頁擋下，封存也 403；目前用 OSTI 書目頁與 LBNL 新聞稿 |
| https://unctad.org/publication/digital-economy-report-2024 | 逾時；可用網路封存 |
| https://www.business-humanrights.org/ | 403；已改用其他來源 |
| 附錄 B 各組「被擋的網址」 | 多數已有替代來源；沒有替代來源的已在該處註明 |

## 5. 要交給誰，或需要使用者決定的事

**給 S0（請記入 `REGISTRY.md` 決策紀錄，並更新 S6 狀態）**：
- 2026-12-17 使用者決定：S6 改為「產業全貌、越廣越好、不太學術」；`issue` 第一標籤擴為 13 個；先不分期；學術型要求（`historiography.md`、讀物 80 筆）延後。
- S6 狀態：第一輪完成，243 事件，待查證 19 筆。

**給 SZ（若要上網站）**：S6 的 `issue` 第一標籤是 13 個（見 `data/README.md`）；沒有分期標題與分期分布行；歐盟與國際組織事件的 `country` 寫法見 `data/README.md`。

**跨主題連結**：已在 `linked_ids` 引用 S1-T054、S1-T057、S1-T096、S1-T111、S1-T168、S1-T245，以及 S3-T113、S3-T120、S3-T141、S3-T144、S3-T148、S3-T151、S3-T155、S3-T159、S3-T160、S3-T161、S3-T162 等。和 S5 沒有重疊。

**需要使用者決定**：下一輪先做什麼。可以選的有：補查證（全文核對與待查證 19 筆）、補地理缺口、補 `cases.md`／`activities.md`／`concepts.csv`、或區域報告與跨國連結。

---

## 附錄 A：第一步紀錄（研究計畫、產業地圖、可取得性盤點、使用者決定）

---

### 1. 做了什麼

- 讀了 `CLAUDE.md`、`REGISTRY.md`、交接檔，並從 S1、S3 的 `timeline.csv` 篩出可以引用的事件（見第 5 節）。
- 擬了研究計畫與分期架構（本節下方）。
- 實際測試約 40 個來源、約 60 個網址（2026-12-17，curl 直接請求；只抓前 2 KB 或檢查回應，不大量下載；被擋的試一次網路封存）。結果見第 3 節盤點表。

#### 1.1 研究計畫（第二版：產業全貌，2026-12-17）

使用者指示：先把整個產業的面貌勾勒出來，越廣越好，每部分不必深入，也不用太學術（例如訓練資料的準備背後也有很多產業，包括到海外收購舊書）。

**做法**：以下 11 層、約 70 個子產業都要涵蓋。每個子產業只寫一小段（在哪裡、誰掌握、利益和負擔落在哪），配 1–3 筆事件。表中的企業、地點、案例都是**線索**，蒐集時逐一查證，查不到就刪掉或標「待查證」。

##### A. 礦產與上游材料（`materials`）

| 子產業 | 內容與線索 |
|---|---|
| A1 採礦 | 稀土、銅、鈷、鋰、鎳、錫鉭鎢金（衝突礦產 3TG）、螢石；中國、剛果、智利、秘魯、印尼、澳洲、緬甸（稀土礦） |
| A2 精煉與分離 | 稀土分離、鎵與鍺（鋁、鋅精煉的副產品）、多晶矽；中國主導，Lynas（澳洲／馬來西亞） |
| A3 特殊原料 | 高純石英（美國北卡 Spruce Pine）、氦（卡達、美國、俄羅斯）、氖（烏克蘭）、氟化氫 |
| A4 半導體材料 | 矽晶圓（信越、SUMCO、環球晶、SK Siltron）、光阻、特用氣體、光罩、ABF 載板材料（味之素）；日本比重高 |

##### B. 半導體設備（`equipment`）

| 子產業 | 內容與線索 |
|---|---|
| B1 微影 | ASML（荷蘭），光學 Zeiss（德國）、光源 Cymer（美國） |
| B2 沉積、蝕刻、量測 | 應用材料、Lam、KLA（美國）、東京威力科創（日本） |
| B3 設備零組件 | 歐、日、美的中小型精密供應商 |
| B4 中國國產設備 | 北方華創、上海微電子等，受出口管制推動 |

##### C. 晶片設計與製造（`chips`）

| 子產業 | 內容與線索 |
|---|---|
| C1 設計工具與 IP | EDA 三家（Synopsys、Cadence、Siemens）、Arm（英國，軟銀持有）、RISC-V |
| C2 AI 晶片設計 | NVIDIA、AMD；雲端業者自研（Google TPU、AWS Trainium、Microsoft Maia、Meta MTIA）；ASIC 設計服務（Broadcom、Marvell、世芯、創意）；中國（華為昇騰、寒武紀）；新創 |
| C3 軟體生態 | CUDA 與替代方案（ROCm、華為 CANN），形成鎖定效應 |
| C4 晶圓代工 | 台積電（台灣、亞利桑那、熊本、德勒斯登）、三星、英特爾、中芯國際、日本 Rapidus |
| C5 記憶體 | HBM（SK 海力士、三星、美光）、中國長鑫 |
| C6 先進封裝與測試 | CoWoS、日月光、Amkor、長電；馬來西亞檳城、越南、台灣 |

##### D. 伺服器、網路與物流（`hardware`）

| 子產業 | 內容與線索 |
|---|---|
| D1 伺服器組裝 | 鴻海、廣達、緯創、英業達、美超微；組裝地點從中國移往台灣、墨西哥、越南、泰國、美國德州 |
| D2 零組件 | PCB、電源（台達、光寶）、散熱與液冷（奇鋐、雙鴻、Vertiv） |
| D3 網通與光通訊 | 交換器、光通訊模組（中國、美國）、矽光子 |
| D4 海底電纜與骨幹網路 | SubCom、NEC、ASN；華為海洋出售；雲端業者自建纜線；登陸站的地緣政治 |
| D5 物流與灰色市場 | 晶片空運；GPU 經新加坡、馬來西亞等地轉運中國的走私案 |

##### E. 資料中心（`datacenter`）

| 子產業 | 內容與線索 |
|---|---|
| E1 開發與營運 | Equinix、Digital Realty 等營運商與 REIT；聚落：北維吉尼亞、都柏林、新加坡與柔佛、亞利桑那、墨西哥克雷塔羅、西班牙阿拉貢、印度孟買、海灣國家 |
| E2 營建與設備 | 營建、變壓器與開關設備短缺、柴油發電機 |
| E3 選址與在地爭議 | 稅收優惠、土地、噪音、農地轉用、社區抗爭 |
| E4 國家級布局 | 中國「東數西算」、海灣國家園區、北歐冷氣候選址 |

##### F. 能源與水（`energy`）

| 子產業 | 內容與線索 |
|---|---|
| F1 電力與電網 | 電網容量不足、愛爾蘭與新加坡暫停接電、天然氣電廠 |
| F2 核能 | 重啟三哩島機組、小型模組化反應爐（SMR）合約 |
| F3 再生能源與碳排 | 購電協議（PPA）、企業碳排上升、碳揭露 |
| F4 用水 | 冷卻用水；乾旱地區爭議（智利、烏拉圭、亞利桑那、西班牙） |

##### G. 資本（`capital`）

| 子產業 | 內容與線索 |
|---|---|
| G1 雲端業者資本支出 | 微軟、Google、亞馬遜、Meta 的年度投資規模 |
| G2 主權基金與海灣資本 | 阿聯 MGX、沙烏地 PIF、Stargate 計畫 |
| G3 新興雲端與融資 | CoreWeave 等 GPU 雲、GPU 抵押融資、資料中心債券 |
| G4 投資審查 | 美國 CFIUS、阿聯 G42 撤出中國供應商 |

##### H. 訓練資料（`data`）

| 子產業 | 內容與線索 |
|---|---|
| H1 網路爬取 | Common Crawl、爬蟲與 robots.txt、Cloudflare 封鎖 AI 爬蟲、網站收緊授權 |
| H2 內容授權交易 | 新聞出版商（美聯社、Axel Springer、News Corp 等）、Reddit、Stack Overflow、圖庫、學術出版社 |
| H3 書籍 | 影子圖書館（LibGen、Books3）；**收購實體舊書再掃描**（例如 Bartz v. Anthropic 訴訟揭露的購書掃描，包括向海外收購）；Google Books 前史；出版社授權 |
| H4 影音 | YouTube 影片與字幕、影像授權市場、配音與聲音授權 |
| H5 使用者資料 | 平台修改條款，用使用者貼文訓練（Meta、X、LinkedIn），歐盟的爭議 |
| H6 資料經紀與資料集市集 | 資料仲介、資料授權新創、Hugging Face 資料集 |
| H7 在地語言與主權語料 | 低資源語言（Masakhane）、印度 Bhashini、台灣 TAIDE、各國國家圖書館語料 |
| H8 合成資料與蒸餾 | 用模型產生訓練資料；蒸餾爭議（DeepSeek） |
| H9 評測基準 | 資料集與評測產業 |
| H10 著作權訴訟與法制 | 紐約時報控告 OpenAI、Getty 控告 Stability（英國）、Bartz 和解；日本著作權法第 30 條之 4、歐盟文字與資料探勘例外 |

##### I. 勞動與人才（`labor`）

| 子產業 | 內容與線索 |
|---|---|
| I1 資料標註平台 | Scale AI（Remotasks、Outlier）、Appen、Sama、iMerit；菲律賓、肯亞、印度、委內瑞拉；中國的標註基地 |
| I2 RLHF 與專家標註 | 博士、律師、醫師、作家等按件計酬的遠距工作 |
| I3 內容審核與紅隊 | 肯亞、菲律賓、哥倫比亞 |
| I4 勞工組織與訴訟 | 肯亞內容審核員工會與訴訟（引用 S3-T160）、Data Workers' Inquiry、Fairwork |
| I5 硬體鏈勞工 | 剛果手工採礦、組裝廠勞工、資料中心營建工、移工 |
| I6 研究人才流動 | H-1B 簽證、留學生、中國研究者、各國人才計畫 |

##### J. 模型、雲端與應用（`models`）

| 子產業 | 內容與線索 |
|---|---|
| J1 雲端平台 | AWS、Azure、Google Cloud、Oracle；阿里雲、華為雲；市佔集中 |
| J2 基礎模型公司 | 美國閉源模型；Meta 開放權重；中國（DeepSeek、通義千問、Kimi）；法國 Mistral；阿聯 Falcon；日韓 |
| J3 開放權重與模型平台 | Hugging Face、模型的擴散與再訓練 |
| J4 應用層 | API、推論服務、新創、企業導入、顧問與系統整合、AI 代理 |
| J5 主權 AI | 國家算力計畫：印度 AI Mission、法國、日本、沙烏地、台灣 |
| J6 內容管制 | 中國生成式 AI 備案制度、各國對模型輸出的規範 |

##### K. 消費與社會（`consumer`）

| 子產業 | 內容與線索 |
|---|---|
| K1 使用與普及 | 各國使用比例、中國國內的應用（豆包等） |
| K2 裝置 | AI 手機、AI 電腦、邊緣晶片（高通、聯發科、蘋果） |
| K3 受衝擊的產業 | 客服與 BPO（菲律賓、印度）、翻譯、插畫與遊戲美術、教育 |
| K4 內容與廣告 | AI 生成內容、搜尋流量轉移、新聞業 |
| K5 落差與語言 | 數位落差、語言落差 |

##### L. 汰換、回收與廢棄（`waste`）

| 子產業 | 內容與線索 |
|---|---|
| L1 汰換與二手市場 | GPU 與伺服器的汰換週期、二手 GPU 交易 |
| L2 資產處置產業 | 資料中心設備的拆除、資料銷毀與轉售（ITAD） |
| L3 電子廢棄物流向 | 出口到非洲、東南亞（引用 S1-T057） |
| L4 回收與城市採礦 | 稀土磁鐵回收、貴金屬回收（比利時 Umicore、日本）、UPS 電池回收 |

##### M. 跨段治理（`governance`）

出口管制（美、中、荷、日、韓）；產業補貼（美國晶片法案、歐盟晶片法案、日本、韓國、印度、中國大基金）；關鍵礦產策略與聯盟（礦產安全夥伴關係、美烏礦產協議、美國政府入股礦業公司）；投資審查；關稅（例如美國 232 條款半導體調查）；資料保護與著作權法；AI 法（歐盟、中國、韓國 AI 基本法、美國各州）；能源與環評；電子廢棄物（巴塞爾公約修正、歐盟 WEEE）；國際組織（聯合國 AI 決議、OECD、G7 廣島程序）。

**`issue` 第一標籤（提案）**：交接檔原本是 8 個加 `governance`。為了容納上面的分層，建議改成 13 個：`materials`、`equipment`、`chips`、`hardware`、`datacenter`、`energy`、`capital`、`data`、`labor`、`models`、`consumer`、`waste`、`governance`。待使用者決定。

##### 舊版：第一版分段（2026-12-17，保留對照）

**組織方式**：依鏈的順序分八段，每段回答三個問題：在哪裡、誰掌握、利益和負擔怎麼分配。治理事件另標 `governance`。

| 段 | `issue` 第一標籤 | 主要問題 | 主要來源類型 |
|---|---|---|---|
| 1 原物料 | `materials` | 稀土、鎵、鍺、銅、鈷、高純石英、氦的開採與精煉地理；出口管制 | USGS MCS、IEA 關鍵礦產展望、EU 關鍵原物料清單、中國商務部公告、學術文獻 |
| 2 晶片 | `chips` | EDA、微影、代工、HBM、先進封裝的國家與企業集中 | SIA／BCG 報告、CSET、TSMC 等企業年報、TrendForce 新聞稿 |
| 3 硬體 | `hardware` | AI 伺服器組裝、代工廠位置的移動（台灣、中國、墨西哥、越南等） | 企業年報、新聞、TrendForce |
| 4 資料中心 | `datacenter` | 電、水、土地、電網；選址爭議 | IEA《Energy and AI》、LBNL 報告、Epoch AI 資料中心資料、企業環境報告、新聞 |
| 5 勞動 | `labor` | 標註與內容審核外包（肯亞、菲律賓、印度等）；訓練資料著作權與語言代表性 | 學術文獻、調查報導（TIME 等）、訴訟文件、Fairwork |
| 6 模型與雲端 | `models` | 雲端與模型公司集中；開放權重；中美兩套生態 | Stanford AI Index、Epoch AI、Synergy 新聞稿、OECD.AI |
| 7 消費端 | `consumer` | 各國使用與普及、AI 裝置、使用方式差異 | AI Index、Microsoft AI 擴散報告、ITU、問卷研究 |
| 8 廢棄物 | `waste` | 伺服器／GPU 汰換、電子廢棄物跨國流向、回收 | 全球電子廢棄物監測 2024、巴塞爾公約、學術文獻 |
| 跨段治理 | `governance` | 出口管制、晶片法案、關鍵礦產聯盟、AI 法、巴塞爾公約 | 美國聯邦公報、EUR-Lex、govinfo、中國商務部、日韓台政府 |

##### 共通設定（兩版都適用）

**理論（`historiography.md`）**：全球商品鏈／全球價值鏈、生態不平等交換、AI 的物質性（Crawford 等）、資料殖民主義、數位勞動、科技政治（引用 S3 的整理）。

**與其他主題的分工**：採礦衝突與電子廢棄物的一般環境正義史引用 S1；半導體與晶片地緣政治的歷史（新竹科學園區、台積電成立、美日半導體協定等）引用 S3，S6 只寫和 AI 硬體鏈直接相關、或 GenAI 時代的部分；衛星不收。

**數字的寫法**：每筆產能、市佔、用電量、管制內容都寫資料年份；不同估計並列（例如資料中心用電，IEA 與 LBNL 的估計並列）。

**三輪安排**（照交接檔）：第一輪架構與主要內容；第二輪多語文獻與查證；第三輪區域報告與跨國連結。

#### 1.2 分期架構（提案，待使用者確認）

| 期 | 標題（草案） | 年代 | 代表事件（線索，待查證） |
|---|---|---|---|
| 第一期 | 前史：戰略礦產、半導體海外組裝與廢棄物貿易 | 1990 前 | 美國 Mountain Pass 稀土礦、中國白雲鄂博、1960 年代美國半導體海外組裝（香港、東南亞）、巴塞爾公約（1989，引用 S1-T245） |
| 第二期 | 全球分工成形：代工模式、中國稀土主導、電子廢棄物南移 | 1990–2009 | 中國稀土產量主導、晶圓代工模式擴散（引用 S3-T120）、鴻海等組裝在中國擴張、貴嶼與 Agbogbloshie（引用 S1-T057）、巴塞爾禁令修正案 |
| 第三期 | 資源民族主義與雲端擴張 | 2010–2017 | 2010 中日稀土爭議、WTO 稀土案（2014）、Lynas 爭議（引用 S1-T111）、陶德－法蘭克法案衝突礦產條款、超大型資料中心擴張（引用 S3-T141） |
| 第四期 | 科技戰與晶片短缺 | 2018–2022 | 中興與華為制裁（引用 S3-T151）、2019 日韓出口管制、疫情晶片短缺、美國晶片法案（引用 S3-T155）、2022 年 10 月美國出口管制（引用 S3-T159） |
| 第五期 | GenAI 熱潮與產業鏈的武器化 | 2023 年後 | ChatGPT 後的 GPU 與資料中心競逐、中國鎵鍺出口管制（2023）、ASML 管制（引用 S3-T161）、歐盟 AI 法（引用 S3-T162）、DeepSeek（2025）、中國稀土管制擴大（2025）、資料中心用水與電網爭議 |

說明：
- 分期依 `year_start`；ChatGPT（2022 年 11 月）落在第四期末，第五期從 2023 年起算熱潮的後果。
- 依 `CLAUDE.md` 格式，第二期在 `data/README.md` 的分期分布會寫成「1990–09 年」，第三期「2010–17 年」，第四期「2018–22 年」。

---

### 2. 怎麼確認是對的（本步驟）

- 測試方法：`curl -L`，瀏覽器 User-Agent，逾時 25–40 秒；記錄 HTTP 狀態碼與內容類型。PDF 只請求前 2 KB 確認是 `application/pdf`。
- 被擋（403、逾時、202 驗證頁）的來源：重試一次（換網址或 https），再查一次網路封存 `archive.org/wayback/available`。
- 本步驟沒有下載任何檔案到專案資料夾。

---

### 3. 可取得性盤點（2026-12-17 實測）

| 來源 | 可以自動下載 | 要額外程序（登入、申請、API 金鑰、使用條件、驗證碼） | 要使用者手動下載 | 目前拿不到（原因） | 替代來源 |
|---|---|---|---|---|---|
| USGS《Mineral Commodity Summaries 2025》PDF | ✔（PDF 200，約 10 MB） | | | | ScienceBase 資料頁（JSON 可抓） |
| IEA《Energy and AI》（2025） | ✔（報告頁與 PDF 都可抓） | 詳細資料表需 IEA 帳號（未測，不代為登入） | | | |
| IEA《Global Critical Minerals Outlook 2025》 | ✔（PDF） | 資料探索工具頁可開，下載資料可能需帳號 | | | USGS |
| 全球電子廢棄物監測 2024（ewastemonitor.info） | ✔（報告頁與 PDF，約 8 MB） | | | UNITAR 新聞稿網址 404（已改版） | ewastemonitor.info 本身 |
| Stanford AI Index 2025 | ✔（英文全文 PDF、中文版 PDF、政策摘要） | | | | |
| Epoch AI（GPU 叢集、資料中心、模型資料） | ✔（CSV、ZIP 可直接抓） | 授權 CC-BY，需標出處 | | | |
| SIA／BCG 半導體供應鏈報告 | ✔（頁面可抓） | | | | |
| SEMI 新聞稿 | 首頁可抓 | 完整市場報告要付費 | 新聞稿列表頁 403 | 列表頁被擋 | 網路封存有 2026-12-03 快照；TrendForce 新聞稿 |
| TrendForce 新聞稿 | ✔ | 完整報告付費 | | | |
| TSMC 年報 | ✔ | | | | 其他企業年報逐一測 |
| 美國聯邦公報（BIS 出口管制規則） | ✔（API 回 JSON） | | | | bis.gov 頁面也可抓 |
| congress.gov（晶片法案、CRS 報告） | | API 需金鑰 | | 網頁 403 | govinfo.gov（法律全文，可抓）；everycrsreport.com（CRS 報告）；網路封存有快照 |
| EUR-Lex（歐盟 AI 法、晶片法案） | ✔（偶爾回 202 驗證頁，重試即可） | | | | 歐盟執委會網頁 |
| 中國商務部（出口管制公告） | ✔（https 版可抓） | | | 舊公告的 http 網址轉址失敗，需逐筆找新網址 | China Law Translate、新華社英文版 |
| 中國政府網 gov.cn | | | 可能要手動 | 兩次逾時 | 商務部網站；網路封存有 2026-12-17 首頁快照 |
| 巴塞爾公約秘書處 | ✔ | | | | |
| UN Comtrade（貿易流向） | ✔（公開預覽 API，有筆數限制） | 大量查詢需 API 金鑰 | | | |
| LBNL《2024 美國資料中心用電報告》 | | 網站回 202 驗證頁 | 可能要手動 | 直接抓與網路封存 PDF 都被擋（封存索引有 2026-03 快照，但下載 403） | OSTI 書目頁（可抓，含摘要與 DOI） |
| Google 2025 環境報告 PDF | ✔（約 19 MB） | | | | |
| Microsoft 永續報告、AI 擴散報告 | ✔ | | | | |
| CSET（喬治城） | ✔ | | | | |
| OECD.AI | ✔ | | | | |
| Ember（電力資料） | ✔（網頁與 API） | | | | |
| ITU 統計、Our World in Data（AI） | ✔ | | | | |
| UNCTAD《數位經濟報告 2024》 | | | 可能要手動 | 兩次逾時 | 網路封存有 2026-12-05 快照 |
| Synergy Research（雲端市佔新聞稿） | ✔ | 完整資料付費 | | | |
| Gartner 新聞稿 | ✔ | 完整報告付費 | | | |
| Benchmark Mineral Intelligence | 新聞頁可抓 | 價格與資料付費 | | | USGS、IEA |
| 歐盟關鍵原物料頁面 | ✔ | | | | |
| 日本經產省、韓國產業通商資源部、印度電子資訊部、台灣經濟部、國發會 | ✔ | | | | |
| TIME 調查報導（肯亞標註勞工、Sama） | ✔ | | | | |
| Rest of World、財新英文版、中央社、報導者 | ✔（首頁可抓，個別文章可能有付費牆） | | | | |
| Amnesty（鈷礦報告）、Global Witness | ✔ | | | | |
| Business & Human Rights Resource Centre | | | 可能要手動 | 403 | 網路封存只有 2020 年快照（太舊）；改用 Amnesty、Global Witness |
| Fairwork 評比 | | | | 測的兩個網址 404（網站改版），首頁可開 | 第一輪時從首頁找新網址 |
| Crossref API（論文 DOI 核對） | ✔ | | | | |
| Open Library API（英文書核對） | ✔ | | | | WorldCat |
| DOAJ API（開放取用論文） | ✔ | | | | |
| 博客來 | 產品頁可抓 | | | 搜尋頁 403 | 三民（搜尋頁可抓）；先用其他方式找到產品頁再核對 |
| 三民書局 | ✔ | | | | |
| CiNii（日文） | ✔（API 回 JSON） | | | | |
| 國立國會圖書館 NDL API | | | | 429（流量限制），稍後再試 | CiNii |
| 華藝、國圖博碩士論文網 | 首頁可開 | 全文與部分書目需登入 | 線上不能核對的中文書目，照規定列入「需人工核對」 | | |
| Wikipedia | ✔（只當線索） | | | | |

**第二版補測（2026-12-17，新增分段的來源）**

| 來源 | 可以自動下載 | 要額外程序 | 要使用者手動下載 | 目前拿不到（原因） | 替代來源 |
|---|---|---|---|---|---|
| Common Crawl（網站與索引 JSON） | ✔ | | | | |
| Data Provenance Initiative | ✔ | | | | Crossref 可查其論文 |
| Hugging Face API（模型、資料集） | ✔ | | | | |
| TeleGeography 海底電纜地圖（含 JSON） | ✔ | | | | |
| Data Center Map | | | | 429 流量限制 | Epoch AI 資料中心資料、新聞 |
| CourtListener（訴訟文件） | 網頁可開 | API 需金鑰 | | | chatgptiseatingtheworld.com（AI 著作權訴訟追蹤，可抓） |
| TOP500、Uptime Institute 公開頁 | ✔ | Uptime 完整報告需註冊 | | | |
| Scale AI 部落格、The Verge 標註勞工報導 | ✔ | | | | |
| Rest of World（Remotasks 菲律賓報導） | | | | 測的網址 404，需重找 | 首頁可抓 |
| DAIR、Data Workers' Inquiry、Masakhane、TAIDE | ✔ | | | | |
| WIPO 生成式 AI 專利報告、美國著作權局 AI 報告、日本文化廳 AI 與著作權 | ✔ | | | | |
| 美國礦產安全夥伴關係（國務院） | ✔ | | | | |
| 美國財政部 CFIUS 頁面 | | | | 404（網址改版） | 財政部首頁另找 |
| SEC EDGAR（CoreWeave 等公開說明書） | 全文搜尋 API 可用 | | | 瀏覽頁 403 | EDGAR 全文搜尋 API |
| PitchBook | | 付費 | | 403 | 企業新聞稿 |
| IMF AI 準備度指數 | | | 可能要手動 | 403 | IMF 報告 PDF 另測 |
| ILO 生成式 AI 職業暴露報告 | ✔ | | | | |
| Anthropic Economic Index | ✔ | | | | |
| Similarweb（流量） | 公開頁可抓 | 詳細資料付費 | | | |
| Reuters、Financial Times | | 付費牆 | | 401、403 | 其他新聞來源轉述、網路封存 |
| 日經亞洲、DigiTimes、科技新報、天下雜誌、綠色和平東亞 | ✔（個別文章可能有付費牆） | | | | |

#### 手動下載清單（目前）

| 網址 | 原因 |
|---|---|
| https://eta-publications.lbl.gov/sites/default/files/2024-12/lbnl-2024-united-states-data-center-energy-usage-report.pdf | 驗證頁擋下，封存也 403；可先用 OSTI 書目頁 |
| https://unctad.org/publication/digital-economy-report-2024 | 逾時；可先用網路封存 |
| https://www.business-humanrights.org/ | 403；非必要，可用其他人權組織替代 |

---

### 4. 未解問題

- 分期架構（第 1.2 節）待使用者確認。
- 需人工核對（國圖／華藝）清單：尚無。

### 5. 要交給誰，或需要使用者決定的事

**使用者已決定（2026-12-17，請 S0 記入決策紀錄）：**
- `issue` 第一標籤擴為 13 個：`materials`、`equipment`、`chips`、`hardware`、`datacenter`、`energy`、`capital`、`data`、`labor`、`models`、`consumer`、`waste`、`governance`。（SZ 若依第一標籤分組，需要知道這份清單）
- 先不分期：第一輪只做產業全貌，`overview.md` 暫不寫分期標題，`data/README.md` 暫不寫分期分布行（SZ 解析分期時需注意）。
- 分工與順序照第 3 節盤點與鏈的順序，開工。
- 學術型要求延後（見下）。
- （另見 `REGISTRY.md` 2026-12-17 決策：取消 `readings.csv` 中文至少 15% 的規定；`overview.md` 字數依內容需要增減。）

**需要使用者決定（第二版新增）：**
- ~~`issue` 第一標籤是否由 8 個擴為 13 個~~ → 已決定擴為 13 個。
- ~~學術型要求要不要減量或延後~~ → **已決定（2026-12-17，使用者）：先延後**。第一輪只做產業全貌（`overview.md`、`data/timeline.csv` 等）；`historiography.md`、讀物 80 筆與中文 15% 的要求延後，`overview.md` 不受 5,000 字上限。請 S0 記入 `REGISTRY.md` 決策紀錄。

**需要使用者決定（第一版，尚未回覆）：**
1. 分期架構是否照第 1.2 節。
2. 蒐集分工：除了上面三筆手動下載清單，其餘由 S6 自動抓取，是否同意。
3. 先後順序（建議依鏈的順序：原物料 → 晶片 → 硬體 → 資料中心 → 勞動 → 模型 → 消費 → 廢棄物，治理事件隨段落一起收）。

**預計引用的其他主題事件（`linked_ids`）：**
- S3：S3-T108 新竹科學園區、S3-T113 三星 DRAM、S3-T120 台積電與代工模式、S3-T141 Facebook 呂勒奧資料中心、S3-T144 中國製造 2025、S3-T151 華為實體清單、S3-T154 印尼鎳礦出口禁令、S3-T155 台積電亞利桑那廠與晶片法案、S3-T159 美國 2022 年出口管制、S3-T160 肯亞內容審查員控告 Meta、S3-T161 荷蘭 ASML 管制、S3-T162 歐盟 AI 法、S3-T163 非盟 AI 戰略、S3-T169 美日半導體協定、S3-T180 WTO 資訊科技協定、S3-T207 格陵蘭 Kvanefjeld 稀土。
- S1：S1-T034 鋰三角、S1-T054 剛果鈷礦、S1-T057 Agbogbloshie、S1-T096 Bukit Merah 亞洲稀土、S1-T111 反 Lynas、S1-T133 三星半導體白血病、S1-T168 日月光 K7、S1-T245 巴塞爾公約。


---

## 附錄 B：第一輪各組蒐集紀錄（事件編號已換成 S6-T）

### 第 1 組：查不到、被擋、待查證的項目

#### 查證方式說明（請合併時留意）
- 本組約 75 次 WebSearch 後，整個工作階段的搜尋額度（200 次，多組共用）用盡，之後只能用 WebFetch 直接開網址與 TrendForce 站內搜尋。
- **直接以 WebFetch 打開並核對內容的來源**：WTO DS431、Global Witness 2024 新聞稿與 2022 報告、MP Materials 沿革、FAS（MP 與國防部）、IEA 剛果鈷配額頁、CorpWatch 與 IEEE Spectrum（包頭）、Counterpoint 記憶體市占頁、SK 海力士 HBM3E 新聞、Amkor 沿革、MIDA（MKS 檳城）、Techzine（ASML 供應商東移）、ASML 2023 供應鏈專文、蔡司 EUV 專文、NVIDIA CUDA 部落格、CSIS 兩篇、IEA 資料工具，以及 TrendForce 的 CoWoS、日月光檳城、英特爾檳城、美光廣島、長鑫 HBM3E、SK 海力士印第安納、Amkor 越南各篇。
- **其餘來源**是透過 WebSearch 的結果內容確認（搜尋工具會讀取頁面並回傳摘要與引文），沒有另外用 WebFetch 逐一打開。若要求每個網址都要直接打開，這些需在搜尋額度恢復後補驗：主要是各出口管制事件的新聞與法律事務所頁、Cobre Panamá、邦加錫礦、新疆多晶矽、氖、Spruce Pine、卡達氦、日韓管制、JSR、環球晶、ABF、Cymer、英特爾 High-NA、荷蘭 2024、日本 2023、SEMI、BIS 2024、上海微電子、北方華創、RISC-V、Arm、EDA、H20、中國勸阻 NVIDIA、華為昇騰、Google TPU、世芯、CANN、台積電亞利桑那／熊本／德勒斯登、Rapidus、中芯 7 奈米。

#### 待查證（timeline 中 outcome 標「待查證」者，共 3 筆）
- S6-T014 味之素 ABF：約 95% 市占與「漲價至少 30%」來自媒體與部落格估計，缺味之素官方或研究機構數字。
- S6-T017 上海微電子：28 奈米曝光機是否已交付量產，各來源矛盾（股東貼文曾宣稱後撤回）。
- S6-T041 日月光：Gartner 19% 封測市占的資料年份不詳，僅經 Wikipedia 轉引；應找 Gartner、TrendForce 或 Yole 的 OSAT 排名原文。

#### sections 中標為轉引、待補原始出處的數字
- 剛果鈷 2024 年 22 萬／29 萬噸（約 76%）：USGS MCS 2025 鈷章節 PDF 未直接打開，數字經二手來源轉引。https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-cobalt.pdf
- 初級鎵 99%（2024）、螢石產量（2025）：USGS MCS PDF 經搜尋摘要轉引，未直接打開。
- 東京威力科創 2024 年第三季中國營收 46.9%：經搜尋摘要轉引 TrendForce。
- 全球 EDA 三巨頭市占「八成五以上」：SemiAnalysis 付費頁，只見摘要。
- RISC-V 中國約占核心出貨一半：Asia Times 估計，非正式統計。
- 2024 年各家矽晶圓廠個別市占（環球晶、SK Siltron、Siltronic）：查無可靠公開數字。
- 中國設備國產化率：查無可靠公開數字。
- 各設備零組件廠（MKS、Ichor、VDL、Ultra Clean、VAT）市占：查無公開數字；Ultra Clean、VAT 的東南亞據點未查到。
- 寒武紀 2025 年營收：未查到（搜尋額度用盡前未找到）。
- 創意電子（GUC）2024 年營收與 AI ASIC 客戶：未查到。
- NVIDIA 2024 年 AI 加速器市占：只有 2023 年（Dell'Oro 97%、TechInsights 98%）與 2026 年（約 70%）估計，2024 年各來源方法不同。
- OSAT 市占（日月光、Amkor、長電）2024–2025 年排名：TrendForce 站內搜尋未找到。
- 馬來西亞占全球封測比重（常見說法約 13%）與 2024 年《國家半導體戰略》：搜尋額度用盡，MIDA 對應頁面 404，未能查證，故未收錄。

#### 未收錄、建議後續補充的事件
- 美國 2025 年 MP Materials 之外的稀土計畫（如 Lynas 德州廠，美國政府 2.58 億美元合約）：只有一則來源，未單獨立項。
- 長電科技 2024 年由華潤取得控制權（TrendForce 2024-11-15 標題「board restructuring」）：未打開內文，未收錄。
- 三星 2026 年越南 40 億美元封裝投資（TrendForce 2026-04-10 標題）：未打開內文，未收錄。
- Amkor 亞利桑那 Peoria 封裝廠（2023 宣布、2025 動土）：已在 Amkor 沿革頁看到，但未查《晶片法》補助金額，未單獨立項。
- 鋰、鎳：已有 S1-T034（鋰三角）、S3-T154（印尼鎳礦禁令），本組未重複收錄。
- 南亞（印度）在本組範圍內未找到合適事件（例如印度封測廠計畫），搜尋額度用盡未能補上。

#### 被擋的網址
| 網址 | 原因 |
|---|---|
| https://dialogue.earth/en/pollution/5495-chinese-mining-dump-could-hold-trillion-dollar-rare-earth-deposit/ | HTTP 403，改用 IEEE Spectrum 與 CorpWatch |
| https://www.miningweekly.com/article/lynas-begins-first-heavy-rare-earth-output-outside-china-2025-05-16 | HTTP 403，改用 Argus 與 Malay Mail |
| https://www.semiconductors.org/emerging-resilience-in-the-semiconductor-supply-chain/ | HTTP 403（原擬列入多媒體） |
| https://www.mida.gov.my/national-semiconductor-strategy-nss/ | HTTP 404（網址為推測，可能不存在） |
| https://amkor.com/press-releases/ | HTTP 404 |
| https://en.wikipedia.org/wiki/CoWoS 、 https://en.wikipedia.org/wiki/ASE_Technology_Holding 、 https://en.wikipedia.org/wiki/Semiconductor_industry_in_Malaysia | HTTP 404（條目名稱不存在，僅作線索用） |
| SemiAnalysis（newsletter.semianalysis.com） | 付費牆，只見摘要 |
| Bloomberg 相關報導 | 付費牆，未使用為主要來源 |

#### 格式說明
- sections 部分段落含網址後超過 300 字；去掉網址後大致在 250–400 字，合併時可再刪減。
- 第一標籤：出口管制與跨層政策用 `governance`（共 15 筆），其餘依層用 materials／equipment／chips。


### 第 2 組 notes：查不到、被擋、待查證

#### 查證方式說明（請合併者留意）

- 每筆事件都透過 WebSearch 找到來源，並以搜尋結果的內容摘要核對事實與數字。只有部分來源另用 WebFetch 打開全文：TrendForce 東南亞擴產、微軟肯亞新聞稿、Meta 2Africa、IEA 執行摘要、CRU 決定、Context 克雷塔羅報導、Earthjustice 案件頁、Kontinentalist、Malaysiakini 等。其餘網址沒有逐一以 WebFetch 打開。合併前建議抽查。
- 本組 WebSearch 額度（所有子代理共用 200 次）中途用完，下列項目沒能完成搜尋。

#### 因搜尋額度用完而未收錄或未查證

- AirTrunk 被 Blackstone 與 CPP Investments 收購（2024，澳洲，E1／G3）：Blackstone 新聞稿回 403，沒有其他來源，未收錄。大洋洲因此在本組沒有事件。
- 2Africa 海纜完工狀態：只有 2020 年宣布稿（https://engineering.fb.com/2020/05/13/connectivity/2africa/），完工年份與最終長度（後來報導約 45,000 公里）待查證。
- Microsoft–G42 肯亞資料中心後續進度（2025–2026 是否動工）待查證。
- D2 散熱廠市佔（奇鋐、雙鴻）、光寶電源市佔：未查到公開來源。
- E2 變壓器、開關設備主要廠商名單與市佔：未查。
- F3 企業 PPA 規模（例如 BloombergNEF 年度統計）：未查。
- G3 其他新興 GPU 雲（Lambda、Nebius 等）與資料中心 ABS 債券：未查。
- 海灣國家以外的中東與非洲（埃及、南非）資料中心聚落：未查。

#### 待查證（timeline 內已標註）

- S6-T049 美超微馬來西亞廠：2024 年底是延後還是按時投產，報導互相矛盾。
- S6-T050 中際旭創市佔：過半（產業部落格）與 23.4%（中文報導）兩種估計都沒有原始出處，泰國廠產能也未確認。
- S6-T075 柔佛 Gelang Patah 居民抗議：只有 Kontinentalist 一個來源。
- S6-T064 東數西算總投資約 61 億美元：只有 TechRadar 的引述，官方未公布。
- S6-T091 CoreWeave 75 億美元債務是否以 GPU 抵押：官方新聞稿沒有寫，The Register 指前一筆債務以 GPU 擔保。
- S6-T099 CFIUS 核准 G42 投資 Cerebras：來源是參院銀行委員會少數黨報告，屬黨派觀點。

#### 被擋或無法取得的網址

| 網址 | 原因 |
|---|---|
| https://www.blackstone.com/news/press/blackstone-and-cpp-investments-to-acquire-airtrunk/ | HTTP 403 |
| https://www.datacentermap.com/ | HTTP 429（請求過多），未列入 media |
| bloomberg.com 各文章（如 2024-11-01 資本支出、2026-02-06 資本支出、Foxconn 墨西哥） | 付費牆。S6-T089 的兩筆來源是 Bloomberg，只核對到搜尋摘要；建議合併時補一個免費來源 |
| https://www.submarinecablemap.com/ | 能開，但 WebFetch 只抓到頁面標題，沒有頁面內文 |

#### 其他欄位說明

- S6-T088（IEA 報告）是國際組織發布的全球事件，`country` 留空；座標用巴黎（IEA 總部）。
- lat/lon 都是大約位置。部分事件發生地不明，用公司總部或州的大略中心點，例如 S6-T065 變壓器短缺用美國地理中心，S6-T091、S6-T097 CoreWeave 用紐約都會區。
- S6-T236（馬來西亞許可制）是跨層的出口管制事件，第一標籤用 `governance`，歸在 D5 子產業。
- S6-T088、S6-T082（IEA、LBNL 用電估計）歸在 F1 段落並列說明。
- 事件總數 58 筆，比目標約 45 筆多。合併時可依需要刪減前史或重複性高的事件。


### 第 3 組 notes：待查證、查不到、被擋的來源（2026-12-17）

#### 蒐集條件
- WebSearch 額度與其他組共用，中途多次用完（每小時約補 100 次），部分項目改用已知網址直接開啟；仍有幾項未能補查（見下）。
- 每筆事件的 sources 都是實際開啟過、內容相符的網址；PDF 以 WebFetch 下載後用 pypdf 抽文字核對（著作權局 Bartz 摘要、Getty 判決書、日本文化廳概要、Mozilla 報告、AI4Bharat 報告）。

#### timeline 中標「待查證」的 9 筆
| id | 待查證內容 |
|---|---|
| S6-T142 Nvidia–Anna's Archive | Tom's Hardware 只讀到標題；500 TB、Adobe 等細節來自搜尋摘要（TorrentFreak 連線被重置）。 |
| S6-T121 ANI v. OpenAI | CMS 追蹤頁的頁面日期（2025-06-25）與內容（寫到 2026-07）不一致；2026 年 7 月駁回暫時禁制令一事需以德里高等法院紀錄核對。 |
| S6-T122 日本第 30 條之 4 | 文化廳概要未寫條文加入年份；「2018 年修法」待查證。 |
| S6-T103 歐盟 DSM 指令 | EUR-Lex 網頁（三種網址）WebFetch 與 curl 皆讀不到內文；第 3、4 條內容與 4(3) 機器可讀保留未能直接核對，只確認指令名稱與 2019-04-17 日期（執委會網頁）。 |
| S6-T125 SAG-AFTRA 罷工 | PC Gamer 只讀到標題與副標；95% 票數、同意與揭露條款細節未能核對（NPR 逾時）。 |
| S6-T104 Masakhane | 官網未寫成立年份；year_start=2019 待查證。 |
| S6-T102 ImageNet | 只有 Wikipedia（49,000 人、167 國、1,400 萬張）；Princeton 新聞 403、ImageNet 2010 簡報（image-net.org／stanford）連線逾時。 |
| S6-T155 Data Workers' Inquiry | 網站未寫啟動年份；year_start=2024 待查證。 |
| S6-T156 Remotasks 退出 | 肯亞部分已核對；奈及利亞、巴基斯坦同遭切斷只來自 Rest of World 報導的轉述（nordot 404），原文未開啟。 |

#### 其他未收或待補
- **書籍海外收購**：已確認 Anthropic 向英國 World of Books 購書（Euronews 依華盛頓郵報）。The Atlantic 報導新加坡 2077AI 曾徵求數千本專業書籍（只見於搜尋摘要，Atlantic 無法抓取），未收為事件。其他國家（印度、東歐等）的舊書收購報導沒有找到。
- **菲律賓 Remotasks／Scale 標註工作**：Washington Post 2023 報導 403，未收；菲律賓目前只出現在 sections 文字。
- **Axel Springer–OpenAI（2023）**：Axios 403，未收。
- **Reddit–Google「每年」6,000 萬美元**：CBS 只寫約 6,000 萬美元，未說明每年；Reuters 原文未開啟。
- **Mercor 付給承包者比例（60–70%）、Surge AI 是否曾對外募資**：來源互相矛盾或未開啟，未寫入。
- **LMArena 2025 募資金額**：未查到。
- **LinkedIn 2025 年 11 月擴大到歐盟等地**：只見搜尋摘要（Malwarebytes、Yahoo），未開啟，事件只寫 2024 年部分。
- **I5 硬體鏈**：AI 伺服器組裝（台灣、墨西哥等）與晶圓廠移工的專門報導未能蒐集；馬來西亞電子業移工強迫勞動也未查。
- **I6**：印度 H-1B 申請者比例、各國其他人才計畫（加拿大、英國、阿聯等）未查。
- **H9**：MMLU、Scale SEAL 排行榜、評測新創的市場數字未查。
- **H6**：除 GMI 外，Technavio（2024–29 增加 73.3 億美元）、BCC（2022 年 18 億美元）等估計只見於搜尋摘要，未開啟，未寫入 sections。

#### 被擋的網址
| 網址 | 原因 |
|---|---|
| https://www.washingtonpost.com/world/2023/08/28/scale-ai-remotasks-philippines-artificial-intelligence/ | 403 |
| https://www.jurist.org/news/2026/07/judge-approves-record-1-5-billion-settlement-involving-anthropic/ | 403 |
| https://www.axios.com/2024/05/22/openai-news-corp-content-licensing-deal | 403 |
| https://www.axios.com/2023/12/13/openai-chatgpt-axel-springer-news-deal | 403 |
| https://www.shutterstock.com/press/20508 | 403 |
| https://www.cbc.ca/news/entertainment/harpercollins-using-books-ai-1.7387580 | 403 |
| https://petapixel.com/2025/01/13/ai-companies-are-paying-content-creators-for-their-unpublished-videos | 403 |
| https://www.fastcompany.com/91591196/ai-companies-buying-used-books-by-thousands | 403 |
| https://mbzuai.ac.ae/news/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception/ | 403 |
| https://pib.gov.in/PressReleasePage.aspx?PRID=2182427 | 403 |
| https://www.ithome.com.tw/news/162312 | 403 |
| https://www.computerweekly.com/feature/Sea-Lion-explained-Southeast-Asias-first-large-language-model | 403 |
| https://radar.cloudflare.com/ai-insights | 403 |
| https://www.mozillafoundation.org/en/research/library/generative-ai-training-data/common-crawl/ | 403（改用同機構 PDF） |
| https://www.princeton.edu/news/2025/10/03/hallways-princeton-fascination-human-mind-unlocked-power-deep-learning | 403 |
| https://pulitzercenter.org/stories/how-ai-industry-profits-catastrophe | 403 |
| https://www.nytimes.com/2023/12/27/business/media/new-york-times-open-ai-microsoft-lawsuit.html | 工具無法抓取 nytimes.com |
| https://www.theatlantic.com/technology/archive/2023/09/books3-database-generative-ai-training-copyright-infringement/675363/ | 工具無法抓取 theatlantic.com（Books3 作者查詢工具未能確認） |
| https://www.theverge.com/features/23764584/ai-artificial-intelligence-data-notation-labor-scale-surge-remotasks-openai-chatbots | 工具無法抓取 theverge.com |
| https://www.theregister.com/2024/05/09/stack_overflow_banning_users_who/ | 302 轉址至 TollBit 收費閘道（tollbit.theregister.com），未跟隨 |
| https://www.theregister.com/2025/05/22/irish_data_protection_commission_gives/ | 同上，TollBit |
| https://www.twobirds.com/en/insights/2024/china/liability-of-ai-service-providers-for-copyright-infringement | HTTP 402 Payment Required |
| https://www.nature.com/articles/s41586-024-07566-y | 轉址至登入頁（改用牛津 OATML 頁面） |
| https://kwm.com/global/en/insights/latest-thinking/china-s-first-case-on-aigc-output-infringement-ultraman.html | 轉址至 landing 頁 |
| https://eur-lex.europa.eu/eli/dir/2019/790/oj（及 legal-content HTML 版） | 回傳空白內容，curl 下載 0 位元組 |
| https://www.npr.org/2025/06/25/nx-s1-5445242 、 https://www.npr.org/2025/06/11/nx-s1-5174160/video-game-strike-sag-aftra-agreement 、 https://www.npr.org/2023/12/27/1221821750/... | 連線逾時 |
| https://torrentfreak.com/?p=276172 、 https://torrentfreak.com/anti-piracy-group-takes-prominent-ai-training-dataset-books3-offline-230816/ | 連線被重置 |
| https://image-net.org/static_files/papers/ImageNet_2010.pdf | 連線逾時 |
| https://fair.work/wp-content/uploads/sites/17/2025/05/Fairwork-Cloudwork-Report-2025-FINAL.pdf | 404（2025 版評比分數未能核對，改用 2023 版） |
| https://restofworld.org/2024/scale-ai-remotasks-banned-nigeria-pakistan/ 、 https://nordot.app/1146574091809095977 | 404 |

註：The Register 的 TollBit 轉址與 twobirds 的 HTTP 402，本身就是 H1「收費爬取」已在運作的例子，可作為課堂材料。

#### 建議的跨主題連結
- S6-T149（Sama 肯亞標註）、S6-T152（非洲審核員工會）→ S3-T160（肯亞審核員控告 Meta 與 Sama）。
- S6-T157（剛果對 Apple 刑事告訴）→ S1-T054（剛果手工鈷礦）。
- S6-T126、S6-T127（Meta、X 歐盟用戶資料）→ S3-T148（GDPR）。
- S6-T103（歐盟 DSM 指令）→ S3-T162（歐盟 AI 法）。
- S6-T159（中國標註產業政策）→ S3-T144（中國製造 2025）。


### 第 4 組 notes：待查證、未收、被擋網址

#### 工作條件說明
- 蒐集途中 WebSearch 共用額度（200 次）用完，M 層後半（AI 行動計畫、MSP、美烏協議、關鍵原物料法、232、AI 法等）改用 WebFetch 直接打開已知的官方網址核對，沒有再做關鍵字搜尋。因此部分子產業的地理覆蓋較少，見下方「缺口」。
- 每筆事件的 sources 都是實際打開過、內容相符的網址。例外只有 S6-T214 MSP 的第二個來源是 Wikipedia（只當線索，放在最後）。
- 網址被擋時，改用同一事件的其他來源（見下方被擋清單）。

#### timeline 中標「待查證」或需要注意的項目
| id | 項目 | 問題 |
|---|---|---|
| S6-T171 | 日本 GENIAC 啟動年份 | METI 2024 年 2 月的新聞稿（meti.go.jp）回傳 403。GENIAC 官網沒有寫總體啟動年份，「2024 年 2 月」只出自搜尋結果摘要和 OECD.AI 頁面的網址。已在 outcome 註明「待查證」 |
| S6-T214 | 礦產安全夥伴關係 | 美國國務院頁面（state.gov、2021-2025.state.gov）都回傳 403。只用 IEA 政策頁確認是 2022 年成立和成員名單；「2022 年 6 月」與「2026 年由 FORGE 接替」出自 Wikipedia，已註明待查證 |
| S6-T176 | Kimi K2 發布月份 | Hugging Face 模型卡沒有寫原始發布日，只有 2025.7.15 起的更新紀錄，所以月份寫「2025 年 7 月」 |
| S6-T162 | HyperCLOVA X 發布日期 | Naver Cloud 部落格只寫「2023 年」發布，沒有確切日期。搜尋結果中另一說法是 2024 年 4 月才推出多語版本 |
| S6-T179 | Accenture | 59 億美元與總訂單 806.2 億美元都出自 SEC 8-K 附件（已打開核對）；「約 7%」是本組自行計算 |
| S6-T180 | 聯發科效能數據 | 每秒 22 token 等是廠商自報的數字，沒有獨立測試 |
| S6-T177/010 | Qwen 下載量 | 阿里巴巴自報的數字和 Hugging Face 的統計口徑不同，已並列 |
| S6-T191 | 菲律賓 CXAP 數據 | 產業協會自報，已和 IMF 的評估並列 |

#### 沒有收進 timeline 的項目（範圍內但查不到可核對的來源）
- **聯合國獨立國際 AI 科學小組與全球 AI 治理對話（2025）**：un.org、press.un.org 頁面都回傳 403 或 404，Wikipedia 也是 404。沒有打開可核對的頁面，所以沒有收錄。
- **美國晶片法案在 AI 時代的新發展**（例如 2025 年政府入股 Intel）：搜尋額度用完，沒有查證，所以沒有另立事件，只在 M1 引用 S3-T155。
- **韓國 2025 年 4 月 33 兆韓元半導體支援方案**：搜尋結果摘要（引述路透）提到這項方案，但 fidelity.com 的轉載頁打開時內容沒有載入。只收錄 K-Chips 法修正。
- **華為雲、阿里雲的個別事件**：只有 Synergy 市佔數字（阿里雲 4%）可以核對，華為雲沒有查到。
- **法國國家主權 AI 計畫**（例如 2025 年 AI 行動峰會的投資承諾）：沒有查到，J5 只用 Mistral 帶過。
- **蘋果的終端 AI 晶片／Apple Intelligence**：沒有查到，K2 只收高通、聯發科和 Counterpoint 的資料。
- **印度 BPO 受 AI 衝擊**：沒有查到，K3 只收菲律賓。
- **拉美的 LatamGPT**：只打開官網（https://www.latamgpt.org/），網頁沒有寫發布日期和開發機構（聯絡信箱是 cenia.cl），所以沒有收進 timeline，列為待查證。
- **Agbogbloshie 2021 年拆除**：已有 S1-T057，沒有重複收錄；L3 事件引用 S1-T057。

#### 地理缺口
- 本組 69 筆事件中，**拉丁美洲和大洋洲都是 0 筆**；中東 2 筆（阿聯、沙烏地），非洲 1 筆（南非 Lelapa AI），南亞 2 筆。搜尋額度恢復後，建議補查：拉美的 AI 使用率與 LatamGPT、墨西哥／智利的電子廢棄物、澳洲的稀土回收（例如 Lynas）或資料中心汰換、肯亞的 BPO 與 AI（S3-T160 已收內容審查員案）。

#### 被擋或無法讀取的網址
| 網址 | 原因 | 替代來源 |
|---|---|---|
| https://www.state.gov/minerals-security-partnership/ | 403 | IEA 政策頁 |
| https://2021-2025.state.gov/minerals-security-partnership/ | 403 | 同上 |
| https://www.chinalawtranslate.com/en/ai-labeling/ | 403 | 網信辦原文 cac.gov.cn |
| https://pib.gov.in/PressReleasePage.aspx?PRID=2012375 | 403 | inc42 |
| https://www.pmindia.gov.in/en/news_updates/cabinet-approves-ambitious-indiaai-mission-to-strengthen-the-ai-innovation-ecosystem/ | 403 | inc42 |
| https://www.pmindia.gov.in/en/news_updates/giant-leap-for-india-semiconductor-mission-cabinet-approves-three-more-semiconductor-units/ | 403 | inc42 |
| https://investor.asml.com/news-releases/news-release-details/asml-mistral-ai-enter-strategic-partnership | 403 | mistral.ai 官方公告 |
| https://www.scmp.com/...（大基金三期） | 403 | The Star（轉載路透） |
| https://www.business-standard.com/...（大基金三期） | 403 | 同上 |
| https://www.meti.go.jp/english/press/2024/0202_001.html | 403 | geniac.meti.go.jp |
| https://www.businesswire.com/news/home/20220125006249/en | 403 | Network World |
| https://www.theregister.com/2025/02/07/amazon_q4_fy_2024/ | 轉址到 tollbit（付費爬蟲閘道），沒有處理 | Deep Quarry（引述 10-K） |
| https://www.theregister.com/2024/05/28/china_semiconductor_big_fund_3/ | 同上 | The Star |
| https://www.federalregister.gov/documents/2025/04/16/2025-06591/... | 轉址到 unblock 驗證頁，沒有處理 | Federal Register 公開 API（JSON） |
| https://www.nature.com/articles/s43588-024-00712-6 | 轉址到登入頁 | Crossref API＋Scientific American |
| https://www.un.org/global-digital-compact/en/ai | 403 | 無（該事件未收錄） |
| https://press.un.org/en/2025/ga12709.doc.htm | 頁面沒有載入 | 無 |
| https://www.nasdaq.com/press-release/iron-mountain-to-acquire-itrenew-2021-12-10 | 逾時 | Network World |
| https://recyclingtoday.com/news/iron-mountain-closes-acquisition-of-itrenew | 內容是空的 | Network World |
| https://globalewaste.org/ | 逾時 | ITU GEM 2024 頁面 |
| https://senseable.mit.edu/monitour/ | 憑證錯誤 | 沒有列入 media |
| https://www.welcome-to-sodom.com/ | 網頁沒有片名以外的資訊，無法確認年份與導演 | 沒有列入 media |
| https://www.ewastemonitor.info/ | 連線被重設 | ITU GEM 2024 頁面 |
| https://www.anthropic.com/economic-index | 互動頁面沒有載入內容 | 改用 2025 年 9 月報告頁 |

#### 給合併者的備註
- issue 的第一個標籤：J 層用 `models`（含 J6 中國內容管制，第二個標籤是 governance），K 層用 `consumer`，L 層用 `waste`，M 層用 `governance`。
- 各子產業對應的 id：J1 001–002；J2 003–007；J3 008–010；J4 011–012；J5 013–017；J6 018–019；K1 020–024；K2 025–027；K3 028–031；K4 032–033；K5 034–036；L1 037–038；L2 039–040；L3 041–045；L4 046–050；M1 051–055；M2 056–058；M3 059–062；M4 063–067；M5 068–069。
