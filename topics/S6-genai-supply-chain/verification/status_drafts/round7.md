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

- 期刊與會議論文用 Crossref 比對 DOI，預印本用 arXiv API；報告打開官方頁核對標題、日期、發布機構；中文書用三民或博客來核對書名、作者、出版社、ISBN；中文報導打開網頁核對標題、作者、日期。各筆的核對方法記在暫存資料夾的 `readings_books_notes.md`、`readings_papers_notes.md`。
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

