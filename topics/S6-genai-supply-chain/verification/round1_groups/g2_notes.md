# 第 2 組 notes：查不到、被擋、待查證

## 查證方式說明（請合併者留意）

- 每筆事件都透過 WebSearch 找到來源，並以搜尋結果的內容摘要核對事實與數字。只有部分來源另用 WebFetch 打開全文：TrendForce 東南亞擴產、微軟肯亞新聞稿、Meta 2Africa、IEA 執行摘要、CRU 決定、Context 克雷塔羅報導、Earthjustice 案件頁、Kontinentalist、Malaysiakini 等。其餘網址沒有逐一以 WebFetch 打開。合併前建議抽查。
- 本組 WebSearch 額度（所有子代理共用 200 次）中途用完，下列項目沒能完成搜尋。

## 因搜尋額度用完而未收錄或未查證

- AirTrunk 被 Blackstone 與 CPP Investments 收購（2024，澳洲，E1／G3）：Blackstone 新聞稿回 403，沒有其他來源，未收錄。大洋洲因此在本組沒有事件。
- 2Africa 海纜完工狀態：只有 2020 年宣布稿（https://engineering.fb.com/2020/05/13/connectivity/2africa/），完工年份與最終長度（後來報導約 45,000 公里）待查證。
- Microsoft–G42 肯亞資料中心後續進度（2025–2026 是否動工）待查證。
- D2 散熱廠市佔（奇鋐、雙鴻）、光寶電源市佔：未查到公開來源。
- E2 變壓器、開關設備主要廠商名單與市佔：未查。
- F3 企業 PPA 規模（例如 BloombergNEF 年度統計）：未查。
- G3 其他新興 GPU 雲（Lambda、Nebius 等）與資料中心 ABS 債券：未查。
- 海灣國家以外的中東與非洲（埃及、南非）資料中心聚落：未查。

## 待查證（timeline 內已標註）

- G2-005 美超微馬來西亞廠：2024 年底是延後還是按時投產，報導互相矛盾。
- G2-009 中際旭創市佔：過半（產業部落格）與 23.4%（中文報導）兩種估計都沒有原始出處，泰國廠產能也未確認。
- G2-031 柔佛 Gelang Patah 居民抗議：只有 Kontinentalist 一個來源。
- G2-032 東數西算總投資約 61 億美元：只有 TechRadar 的引述，官方未公布。
- G2-053 CoreWeave 75 億美元債務是否以 GPU 抵押：官方新聞稿沒有寫，The Register 指前一筆債務以 GPU 擔保。
- G2-058 CFIUS 核准 G42 投資 Cerebras：來源是參院銀行委員會少數黨報告，屬黨派觀點。

## 被擋或無法取得的網址

| 網址 | 原因 |
|---|---|
| https://www.blackstone.com/news/press/blackstone-and-cpp-investments-to-acquire-airtrunk/ | HTTP 403 |
| https://www.datacentermap.com/ | HTTP 429（請求過多），未列入 media |
| bloomberg.com 各文章（如 2024-11-01 資本支出、2026-02-06 資本支出、Foxconn 墨西哥） | 付費牆。G2-049 的兩筆來源是 Bloomberg，只核對到搜尋摘要；建議合併時補一個免費來源 |
| https://www.submarinecablemap.com/ | 能開，但 WebFetch 只抓到頁面標題，沒有頁面內文 |

## 其他欄位說明

- G2-038（IEA 報告）是國際組織發布的全球事件，`country` 留空；座標用巴黎（IEA 總部）。
- lat/lon 都是大約位置。部分事件發生地不明，用公司總部或州的大略中心點，例如 G2-026 變壓器短缺用美國地理中心，G2-053、G2-054 CoreWeave 用紐約都會區。
- G2-018（馬來西亞許可制）是跨層的出口管制事件，第一標籤用 `governance`，歸在 D5 子產業。
- G2-038、G2-039（IEA、LBNL 用電估計）歸在 F1 段落並列說明。
- 事件總數 58 筆，比目標約 45 筆多。合併時可依需要刪減前史或重複性高的事件。
