# S7 STATUS（外部課程大綱盤點）

> 最後更新：2026-12-17
> 目前階段：**第二輪完成，使用者確認「夠了」（2026-12-17），不再開新一輪**。手動下載清單使用者決定放棄（2026-12-17），S7 的盤點工作到此結束。第一輪的成果檔保留在 `archive/r1/`。成果檔：`syllabi-catalog.csv`、`readings.csv`、`structures.md`、`overview.md`、`scripts/unit_stats.py`。

## 1. 做了什麼

### 1.1 第一步：研究計畫與可取得性盤點（2026-12-17，已完成）
- 讀完 `syllabi/collected/` 的三份資料（原檔未改動）。
- 實測 40 個網路來源（直接抓取 → Wayback → 部分用瀏覽器），結果見文末附錄的盤點表（第一步原表，保留不改）。

**使用者在盤點後的決定（2026-12-17）**：
- 收錄判準照計畫；研究所課程也收，但分開標示：catalog 的 `notes` 開頭標 `[研究所]`，統計時大學部和研究所分開算；
- 政大 ZU1001 不收；
- 手動下載清單由使用者下載；
- 蒐集順序照建議；
- 涵蓋目標的重點是類型分布，不追求數量。

### 1.2 蒐集
- **使用者資料**：
  - Temple、West Chester、Gothenburg 三份都找到原始網頁或 PDF，逐一核對；
  - Pittsburgh 原網址失效，Wayback 檔案被截斷，只能用使用者 docx 裡的讀物清單；
  - docx 中其餘 13 筆只有課程或學程簡介，沒有單元結構：有原始網頁的改列學程對照，其餘沒有收。
- **網路**：分四批平行蒐集：美國；亞洲；歐洲、大洋洲與研究所；教科書、學會與全球南方。每批都下載原始大綱，從原文抽出單元順序。另補 Mahidol ICIR 211（從 Wayback 取得）。
- **收錄結果**：
  - `syllabi-catalog.csv`：43 門課，大學部 35、研究所 8。
  - 地區：North America 15、East Asia 11、Europe 6、South Asia 5、Southeast Asia 4、Oceania & Pacific 1、Latin America & Caribbean 1。
  - 學校類型：研究型、區域州立、文理學院、社區學院、美國大學海外分校、暑校、預科都有。
- **`readings.csv`**：12 本教科書與讀本，附目錄結構和「被哪門課指定」的證據。
- **學程層級資料**（沒有單元結構）：Maastricht、Pompeu Fabra、Auckland、Otago、NUS、HKBU、HKU、CUHK、上智、早稻田、Linköping、Sussex、UCSB、Leipzig、Freiburg、UNCG、Uniandes、Northwestern Qatar，寫在 `overview.md` 第六節。
- **學會指引**：Global Studies Consortium、AAC&U、AASCU、ISA、Erasmus Mundus、Global Studies Association（北美、英國）、日本的大學附屬學會。結論是沒有任何一個提出導論課的建議架構。

### 1.3 分析
- 從資料歸納出 9 種結構類型（A–I），定義、優缺點和實例寫在 `structures.md`。
- 用 `scripts/unit_stats.py` 把每個單元編進 20 個類別，算出現頻率和第一次出現的位置，大學部和研究所分開。
- `overview.md`：做法、評量、地區與學校類型的差異、S1–S6 主題的對照、教科書、學會、缺口。

### 1.4 第二輪（2026-12-17）
- `syllabi/collected/` 沒有新檔案，手動下載清單還沒處理。
- 兩批平行蒐集：
  - **非洲、中東、拉美**：收 5 門有單元順序的課。其中奈及利亞國立開放大學 INR 394、DES 315，土耳其 Ankara 大學國關系與地理系各一門，共 4 門收進 catalog（S7-C044–C047）。UNAM Acatlán「Globalización–Regionalización」是第 8 學期選修，不是導論，沒收。另有 7 筆學程層級資料。
  - **台灣**：收 13 門。10 門收進 catalog（S7-C048–C057，含臺北大學研究所 1 門）。臺大 INTL2200（只有讀物、沒有主題）、臺大 PS4642（沒有週次）、文藻服務學習課（不是全球化課）沒收，寫在 `overview.md` 當類型參考。
  - 兩批都在中途用完網路搜尋額度，沒搜完的範圍見 4.2 節。
- catalog 從 43 筆增為 57 筆：大學部 48、研究所 9。舊的 43 筆 id 和內容不變，新筆接在檔尾。
- `scripts/unit_stats.py`：地區分組改成北美、亞洲（台灣以外）、台灣、其他，重算全部統計。
- **Open Library**：今天連得上，12 本全部核對。改正兩筆年份：Lechner & Boli 第 6 版 2020 → 2019，Barndt 第 2 版 2008 → 2007。
- `structures.md`、`overview.md` 更新數字並加入新例；`overview.md` 新增「台灣」一節。

## 2. 怎麼確認是對的（可以重做的檢查）

| 檢查 | 方法 | 數量／結果 |
|---|---|---|
| 每門課都有原始文件 | catalog 的 `url` 都是原始網址；從 Wayback 取得的在 `notes` 寫了時間戳；原檔存在 scratchpad，不放進專案 | 43/43 有網址。Pittsburgh 只有使用者 docx 的讀物清單，`structure_type` 標「待查證」 |
| 單元順序是從原文抽出的 | 分批抽取後，我逐字抽查原檔：Temple（逐週）、West Chester（五部分）、UGA（9 個模組和模擬題目）、Macalester（A–E 段）、Warwick（10 週）、UIUC GLBL 501（8 週，以 docx 為準）、Mahidol（12 週，自己抽） | 7 份抽查全部相符 |
| 檔案完整 | PDF 用 pypdf 數頁數；找剛好 1,048,576 bytes 的截斷檔 | 只有 Pittsburgh 的 Wayback 檔被截斷（已排除）；其他都完整 |
| 去重 | Temple 在使用者資料和美國批次各出現一次；AUD Understanding the Global 在亞洲和全球南方兩批各一次 | 各留一筆 |
| 統計可以重算 | 在 `syllabi/S7-external/` 下執行 `python scripts/unit_stats.py`，輸出 CSV | 數字和 `structures.md` 的表一致 |
| 關鍵字編碼的品質 | 逐筆檢查編碼結果，修正系統性誤判：transnational 被算成國家、food security 被算成安全、people 被算成遷移、Logistics（課務）被算成物流 | 沒有人工雙編碼，見 `structures.md` 第四節的限制 |
| S1–S6 對照 | 先用關鍵字找候選，再逐筆人工剔除誤判 | 結果見 `overview.md` 第四節 |
| 文字中的數字 | 寫完後用資料重新核對 | 改正兩處：課名含 Global Studies 的是 11 門，不是 13 門；刪掉「健康單元多在 2020 年後」，因為樣本本來就幾乎都在 2020 年後。另外改正三處說法：Friedman 和 Ghemawat 的對讀、考試比重的例子、預告主修分組的例子 |
| 第二輪單元抽查 | 用 22 個單元標題比對原檔文字：臺師大 GBU0001、GBU0002、EAU0195，陽明交大，屏科大，臺科大，中央，臺北大學，奈及利亞 INR 394，Ankara 國關系 | 22/22 相符（屏科大一項是 PDF 換行造成的字串斷開，人工確認相符） |
| 第二輪新增不影響舊資料 | 比對重建前後 catalog 前 43 筆的 id、institution、country | 相同 |
| Open Library（第二輪） | `openlibrary.org/search.json` 依書名＋作者查；版本用 `/works/<id>/editions.json` 查 | 12/12 有紀錄。Steger 第 6 版：OUP 2023，ISBN 9780192886194。Lechner & Boli 第 6 版：2019，ISBN 9781119409946。Barndt 第 2 版：2007-12-28，ISBN 9780742555570。Rivoli 有 2014、2015 年版。Snarr 有 2021 年版 |
| 教科書書目（第一輪） | 規則要求用 Open Library 或 WorldCat 核對。Open Library 用 curl 試兩次、瀏覽器試一次都逾時，照規則停止；改用出版社頁（Wiley、UC Press、OUP、SAGE、Rienner、Bloomsbury 目錄 PDF）、Project MUSE 和館藏目錄掃描（HU Berlin）核對 | 12 本中有 9 本的書名、作者、版次、出版社都和出版社頁或館藏目錄相符；Rivoli、Barndt、Snarr 的部分欄位待查證（見 4.2 節） |

## 3. 結論（重點）

1. **常見的做法**：
   - 「面向型」最多，大學部 15 門：經濟、政治、文化等面向，各占一段；
   - 其次是「議題清單型」12 門、「論題型」8 門、「歷史奠基型」5 門（第二輪的台灣課多是議題清單型和論題型）；
   - 少數課有鮮明設計：議題 × 區域矩陣（德里 AUD）、論題型（京都大學、Macalester、UT Tyler、Gothenburg）、實作型（UGA 模擬、UNT 工作坊）、地點型（Semester at Sea）。
2. **共同核心**：
   - 經濟（77%）、導論（72%）、國家與政治（66%）、文化（66%）是大學部最常見的單元；
   - 「未來與全球公民」幾乎都放在最後，「社會運動」也偏後。
3. **歷史**：只有 34% 的大學部課有歷史單元，台灣 10 門中只有 1 門；有的話，多半放在前段。
4. **地區差異**：
   - 北美較多安全、人權與性別、方法與技能，評量偏寫作；
   - 亞洲（台灣以外）較多社會運動和本國或本區域案例，考試比重較高；
   - 台灣很少有歷史、區域案例和商品鏈單元，常有明確的學科角度（政經、世界體系、文化）。
5. **S1–S6 的對照**：
   - **S2 戰爭**、**S4 發展**：外部常見，但框架不同。戰爭多以「安全」切入，發展很少用 SDGs 框架；
   - **S1 環境正義**、**S3 科技**：有相關單元，但很少以本專案的角度處理；
   - **S6**：商品鏈常被當成開場案例，但 AI 幾乎沒有；
   - **S5 天空治理**：只出現在 UGA 一場模擬。
6. **學會**：沒有任何學會提出導論課的建議架構。最接近的是 AASCU 的七個 Global Challenges。

## 4. 未解問題

### 4.1 手動下載清單（2026-12-17 使用者決定放棄，清單保留供日後參考）

| # | 項目 | 網址 | 原因 |
|---|---|---|---|
| 1 | Pittsburgh PS 0550（2021 秋）大綱 | https://www.horiadijmarescu.com/uploads/1/2/6/0/126022046/intro._to_global_studies-compressed.pdf | 原網址 404；Wayback 檔被截斷在 1 MB |
| 2 | Auckland GLOBAL 102 課程大綱 | https://courseoutline.auckland.ac.nz/dco/course/GLOBAL/102 | 要登入大學帳號 |
| 3 | 東海「全球化」通識大綱 | https://national.gcp.thu.edu.tw/view/112/2/3186 | 伺服器 500，沒有封存 |
| 4 | UPF 23236 Introduction to Global Studies 課程指南 | 從 UPF Estudis Globals 課程頁點進 23236 | 403，沒有封存 |
| 5 | Universidad de Cantabria（EUNICE）Introduction to Global Studies 課程指南 2024 | https://web.unican.es/consejo-direccion/vcinternacionalizacion/Documents/Global%20Studies/Guia_docente_Global_Studies_2024.pdf | 連線失敗，沒有封存 |
| 6 | University of Sydney INGS1003 單元大綱 | https://www.sydney.edu.au/units/INGS1003/2024-S1C-ND-CC | 連線被重設，沒有封存 |
| 7 | CUHK GLSD1001 Introduction to Global Studies I | https://glsd.ssc.cuhk.edu.hk/?p=585 | DNS 解析失敗，沒有封存 |
| 8 | 早稻田 Introduction to Global Studies 課綱 | 早稻田 syllabus 系統（課號 9800010101） | 403；課表 PDF 有 Wayback 20260418，但只是課程清單 |
| 9 | 獨協大學 Understanding Global Studies | https://www.dokkyo.ac.jp/research/syllabus/2025/0102/0102_27380_ja_JP.html | 網站維護中（503） |
| 10 | 同志社大學 グローバル・スタディーズ入門 | https://syllabus.doshisha.ac.jp/html/2020/1800/31800002002.html | 403，沒有封存 |
| 11 | 上智大學 AG741／AG745 | 上智 syllabus 查詢系統 | 動態查詢，未試 |
| 12 | Uniandes GLOB-1000 Introducción a los estudios globales | https://cienciassociales.uniandes.edu.co/wp-content/uploads/2025/07/pensum-estudios-globales.pdf | 403，沒有封存 |
| 13 | UC Berkeley GLOBAL 10A 大綱 | bCourses | 要登入 |
| 14 | ISA 2021 論壇〈The Introductory Course in IR: Regional Variations〉 | https://doi.org/10.1093/isp/ekaa009 | 付費牆，需圖書館存取 |
| 15 | Global Studies Consortium 官網 | https://globalstudiesconsortium.org/ | TLS 憑證錯誤 |
| 16 | 中山大學 Introduction to Globalization（網路大學） | https://cu.nsysu.edu.tw/info/10061898?lang=en | 連線被重設，沒有封存 |
| 17 | 成大課程查詢系統，以「全球」查詢 | https://course.ncku.edu.tw/ | 動態表單 |
| 18 | 陽明交大「全球議題」官方課綱（核對鏡像站） | timetable.nycu.edu.tw，課號 561037 | 動態頁 |
| 19 | 南臺科大含「全球化」週次的附件 | https://my.stust.edu.tw/sys/read_attach.php?id=2596484 | 無回應，沒有封存 |
| 20 | İstanbul Gelişim ITR315 Introduction to Globalization 週次內容 | https://gbs.gelisim.edu.tr/en/course-contents-by-week-2-78-8617-2 | 自動抓取時重新導向迴圈，用瀏覽器可能可以 |
| 21 | EAFIT Introducción a los Estudios Internacionales | EAFIT 國際商務學系課程頁的 microcurrículos | TLS 憑證問題，沒有繞過 |
| 22 | UACH（Chihuahua）Estudios Globales | https://cdn.uach.mx/pe/2024/fcpys/1357/P03-503-22.pdf | DNS 解析失敗，沒有封存 |
| 23 | Anáhuac México 課程地圖 | https://www.anahuac.mx/mexico/2025/Lic/MapaCurricular/egl_dglo.pdf | 連線被重設 |
| 24 | UNAM Asuntos Internacionales I | https://epaginapersonal.unam.mx/app/webroot/files/6198/ASUNTOS_INTERNACIONALES_I_(2)_compressed.pdf | 連線被拒 |

### 4.2 待查證
- **書目**（Open Library 已核對，見第 2 節；以下仍待查）：
  - Rivoli、Barndt、Snarr & Snarr 的完整目錄；
  - McCormick 第 3 版（2025）的目錄。
- **Payne《Global Issues》第 5 版**：只有 Midwestern State 2023 的大綱引用，沒有核對，未收進 `readings.csv`。
- **catalog 中標「待查證」的欄位**：
  - 年份：West Chester、Mahidol、SUSTech、JNU、香川；
  - 評量：Gothenburg、OLFU、香川、檀國的配分；
  - FIU 指定書「Toxic」的作者；
  - Temple 封面寫 Spring、課表日期卻是秋季；
  - Basel 的日期和課次對不上；
  - Mahidol、SUNY Oswego 的配分前後不一致。
- **第二輪的待查證**：
  - Ankara 國關系那門是第幾年的課、地理系 COG 135 的年份；
  - 陽明交大那筆取自第三方鏡像站 coz.aa.nycu.edu.tw，官方頁是動態載入，需要以官方頁核對；學分欄寫 0，待查證；
  - 臺科大 TCG081301 屬哪個系所；
  - 淡江（2010）、中央（2013）、臺北大學（2011）是舊大綱；
- **第二輪沒搜完**（網路搜尋額度用完）：巴西、阿根廷、智利、加勒比海、南非大學手冊、肯亞、迦納、AUB／AUC 的目錄頁、以色列；台灣的東吳、輔仁、中興、暨南。
- **沒找到公開大綱的地區**：波斯灣國家、黎巴嫩、埃及的大學；韓國本土大學的大學部課程。

## 5. 要交給誰、需要使用者決定的事

**給 SY 的重點**（SY 讀 `overview.md` 和 `structures.md` 即可）：
- 九種結構類型和各自的優缺點都有實例可以參考。例如：
  - AUD 的「議題 × 區域」矩陣；
  - Temple 的「導論課預告主修分組」；
  - UGA 的「兩週一個模擬」節奏；
  - West Chester 的商品鏈作業。
- 台灣的對照（`overview.md` 第三節「台灣」）：只有臺師大有名為「全球研究導論」的大一必修，用的是北美、英國教科書；其他學校多是有學科角度的通識「全球化」課，很少有歷史單元和區域案例。
- 常見單元的典型順序：導論 → 歷史、理論 → 經濟 → 治理、發展 → 政治、安全、環境、文化、遷移 → 人權、科技 → 健康、社會運動 → 未來。
- S1–S6 的主題中，S1、S3、S5、S6 在外部導論課裡少見或角度不同；S2、S4 常見，但框架不同。
- 教科書的章節結構：Smallman & Brown、Campbell 等、Steger、Juergensmeyer、McCormick 各自代表一種排法。

**使用者決定（2026-12-17）**：
1. 手動下載清單：放棄，不再補進 catalog。
2. 土耳其的區域分類：維持「Middle East & North Africa」。

---

## 附錄：第一步的可取得性盤點表（2026-12-17，原表保留）

方法：curl 直接抓（瀏覽器 User-Agent，逾時 25 秒）→ 失敗者查 Wayback availability API → 部分再用 App 內瀏覽器試一次。

| 來源 | 可以自動下載 | 要額外程序（登入、申請、API 金鑰、使用條件、驗證碼） | 要使用者手動下載 | 目前拿不到（原因） | 替代來源 |
|---|---|---|---|---|---|
| Temple 2096 大綱 PDF（使用者資料） | ✅ 200，113 KB | | | | |
| Pittsburgh PS 0550 大綱 PDF（使用者資料） | | | | 原網址 404 | Wayback 2021-09-25（後來發現被截斷） |
| West Chester GST 110 大綱 PDF（使用者資料） | ✅ 200，217 KB | | | | |
| Gothenburg GS1621 讀物清單（使用者資料） | ✅ 200 | | | 課程頁本身 403 | ✅ 課程頁有 Wayback 2026-08 |
| Auckland GLOBAL 102 課程大綱（courseoutline） | | 需大學帳號登入 | 若使用者有帳號 | 一般人無法取得 | 學程頁有 Wayback 2026-05（只有學程結構） |
| Auckland BGlobalSt 學程頁 | | | | 直接抓 406 | ✅ Wayback 2026-05 |
| Berkeley Global Studies 修課規定 | ✅ 200 | | | | |
| Pompeu Fabra 學程 PDF | | | | 直接抓 403 | ✅ Wayback 2025-04 |
| Maastricht BGS 2025–26 PDF | ✅ 200，125 KB | | | | |
| 東京大學 Global Komaba 頁 | ✅ 200 | | | | |
| UCSB Global Studies 網站 | | | | 連線失敗，無 Wayback | 改用 UCSB 課程目錄 |
| UIUC 課程表 | ⚠️ 202 空回應 | | | | 改搜 cgs.illinois.edu |
| UIUC GLBL 501 大綱（研究所） | | | | 直接抓 403 | ✅ Wayback 2026-04 |
| Open Syllabus（首頁） | ✅ 200 | Analytics 有 Cloudflare 驗證；只提供統計與書目，不提供大綱原文 | 驗證要使用者自己通過 | | |
| Wiley：Campbell 等 | ✅ 新版商品頁 200 | | | 舊目錄頁轉址、無 Wayback | 出版社試讀 PDF |
| Bloomsbury：McCormick 目錄 PDF | ✅ 200，478 KB | | | | |
| UC Press：Juergensmeyer | ✅ 200 | | | | |
| Project MUSE：Smallman & Brown | ✅ 200（目錄頁） | 全文需機構訂閱（不需要） | | | |
| Open Library API | | | | 逾時 | WorldCat、出版社頁 |
| Otago GLBL 110 | | | | 直接抓 403 | ✅ Wayback 2025-07 |
| Freiburg 模組手冊 | | | | 連線失敗 | ✅ Wayback 2020-02 |
| Leipzig 課程目錄 PDF | ✅ 200，300 KB | | | | |
| HKUST SOSC2290 大綱 PDF | ✅ 200，179 KB | | | | |
| HKU Global Studies 主修說明 PDF | ✅ 200，26 KB | | | | |
| 政大 ZU1001 全球研究導論 | ⚠️ 第一次 200，之後逾時 | | 可能需校內網路 | 無 Wayback | （使用者決定不收） |
| 東海「全球化」通識大綱 | | | | 500、無 Wayback | |
| 中央大學全球化課程 PDF | | | | 404、無 Wayback | |
| UNC Greensboro IGS 200 | ✅ 200 | | | | |
| FIU IDS 3315 | | | | 404 | ✅ Wayback 2025-03 |
| York（SUNY Oswego）Global Issues | ✅ 200，282 KB | | | | |
| Midwestern State 2025 | ✅ 200，495 KB | | | | |
| UGA INTL 1100 | ✅ 200，479 KB | | | | |
| UT Tyler POLS 3391 | | | | 404 | ✅ Wayback 2026-01 |
| Brandeis IGS 10a | | | | 403；瀏覽器轉到另一門課 | 無 Wayback |
| Semester at Sea IE 300 | ✅ 200，313 KB | | | | |
| CUNY OER | ✅ 200 | | | | |
| UVA 課程架構 PDF | | | | 404 | ✅ Wayback 2026-05 |
| Global Studies Consortium／Association 指引 | | | | 搜尋找不到 | |
