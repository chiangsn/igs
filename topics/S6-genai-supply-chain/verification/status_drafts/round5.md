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
- 核對紀錄在 `C:\Users\shunn\AppData\Local\Temp\claude\s\431780844458\scratchpad\concepts_verify.md`（暫存資料夾）。

### 4. 要交給誰

- 給 S0：S6 狀態可更新為「五輪完成：306 事件、15 個案例、7 個活動、32 個概念」。
- 給 SZ：S6 的 `concepts.csv` 比 S3 多了 `layer`、`timeline_ids` 兩欄（S4 也有 `timeline_ids`）。

---

