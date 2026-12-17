# readings_books 核對紀錄（books 組）

查核日期：2026-12-17。共收 33 筆（英文 24、中文 9）。

## 核對方法的偏離（重要）

- **Open Library 整段時間連不上**（openlibrary.org 連線逾時，本機 Python 與 WebFetch 都一樣），Google Books API 回 429，網路封存（web.archive.org）無法使用。所以英文書**沒有用 Open Library 核對**，改用：Crossref API（有 DOI 的學術書）、出版社頁、Publishers Weekly 書目頁（有書名、作者、出版社、ISBN）、博客來外文書頁（有出版社、日期、ISBN），以及可信機構頁。每筆都至少打開一個頁面核對書名、作者、出版社、年份，摘要依該頁的書介或書評撰寫。
- 博客來中途出現暫時封鎖（HTTP 484／"Connection is temporarily unavailable"），被擋的頁面沒有重試，改用其他來源。
- 網頁中未發現給 AI 的指示文字。博客來頁面有一則書展橫幅寫著 "Hello, I am Agent. 你好！今天需要什麼協助？"，判斷是行銷活動標題，不是指示，已忽略。

## 逐筆核對（一行一筆）

| # | 書目 | 核對方法 | 結果 |
|---|---|---|---|
| 1 | Crawford, Atlas of AI (2021) | 博客來外文書頁 F016269955 | 通過：Yale UP，2021/04/06，ISBN 9780300209570 |
| 2 | Gray & Suri, Ghost Work (2019) | 博客來外文書頁 F014342087 | 通過：Houghton Mifflin，2019/05/07，ISBN 9781328566249 |
| 3 | Roberts, Behind the Screen (2019) | 博客來外文書頁 F014401170 | 通過：Yale UP，2019/06/25，ISBN 9780300235883 |
| 4 | Couldry & Mejias, The Costs of Connection | Crossref（DOI 10.1515/9781503609754）＋ LSE Research Online 摘要頁 | 通過。Crossref 的電子版 issued 2020；LSE 頁與印刷版為 2019，採 2019 |
| 5 | Hu, A Prehistory of the Cloud (2015) | Crossref（DOI 10.7551/mitpress/9780262029513.001.0001，MIT Press 2015）＋ Penguin AU 書介頁 | 通過（Crossref type 標為 edited-book，但只有一位作者，屬 metadata 問題） |
| 6 | Casilli, Waiting for Robots (2025) | Publishers Weekly 頁 9780226820958 | 通過：有英譯本，Univ. of Chicago Press，2025 年 1 月，譯者 Saskia Brown；收英譯本 |
| 7 | Miller, Chip War (2022) | Publishers Weekly 頁 9781982172008 | 通過：Scribner，2022 年 10 月 |
| 8 | Hao, Empire of AI (2025) | Penguin Random House 書頁 | 通過：Penguin Press，2025/05/20 |
| 9 | Murgia, Code Dependent (2024) | Publishers Weekly 頁 9781250867391 | 通過：Holt，2024 年 6 月 |
| 10 | Kara, Cobalt Red (2023) | Publishers Weekly 頁 9781250284303 | 通過：St. Martin's，書評日期 2022/10，出版月份 January，即 2023 年 1 月 |
| 11 | Pitron, The Rare Metals War | Scribe 出版社頁 | 通過。該頁是 2024 增訂版（Updated Edition，2024/11/05，ISBN 9781957363905），所以 year 填 2024；首個英譯版為 2020 年（搜尋結果的 Kirkus／PW 資訊，未逐頁打開） |
| 12 | Conway, Material World (2023) | Publishers Weekly 頁 9780593534342 | 通過：Knopf，2023 年 11 月。美版副標題 "The Six Raw Materials That Shape Modern Civilization"（英版為 "A Substantial Story of Our Past and Future"） |
| 13 | Abraham, The Elements of Power (2015) | NetGalley 書頁（Yale 出版社頁顯示 "No Books Found"） | 通過：Yale UP，2015/10/27，ISBN 9780300196795 |
| 14 | Muldoon, Graham & Cant, Feeding the Machine (2024) | 牛津網際網路研究所（OII）出版品頁 | 通過：Canongate，2024 年 7 月（英版）；美版為 Bloomsbury，ISBN 9781639734962 |
| 15 | Farrell & Newman, Underground Empire (2023) | Publishers Weekly 頁 9781250840554 | 通過：Holt，2023 年 9 月 |
| 16 | Srnicek, Platform Capitalism (2017) | Wiley/Polity 書頁 | 通過：Polity，2017 年 1 月，ISBN 9781509504862 |
| 17 | Zuboff, The Age of Surveillance Capitalism (2019) | Hachette 書頁 | 通過：PublicAffairs，2019/01/15 |
| 18 | Lee, AI Superpowers (2018) | Duke Judicature 推薦文頁（書目＋內容）＋搜尋結果 | 通過：Houghton Mifflin Harcourt，2018。出版社書介頁沒打開（PW 沒有書介、Blackwell's 回 403），摘要依 Judicature 頁 |
| 19 | Jevons, The Coal Question (1865)（經典） | Econlib 全文頁（Macmillan 1865 初版；網站收的是 1866 第二版） | 通過；第七章 "Of the Economy of Fuel" 有 Jevons 悖論原文，已確認。全文公開，access=open |
| 20 | Beblawi & Luciani (eds.), The Rentier State (1987)（經典） | IAI 出版品頁 | 通過：Croom Helm，1987/11/30，ISBN 978-0-7099-4144-6；另有 Routledge 重印版 |
| 21 | Jones, Work Without the Worker (2021) | Penguin Random House 頁（Verso 書） | 通過：Verso，2021/10/05，ISBN 9781839760433 |
| 22 | 新增：Marx, Hyperscale (2026) | Penguin Random House 書頁 | 通過：Riverhead Books，2026/10/20，ISBN 9798217048526 |
| 23 | 新增：Lepawsky, Reassembling Rubbish (2018) | Crossref（DOI 10.7551/mitpress/11111.001.0001，MIT Press 2018）＋ Penguin AU 書介頁 | 通過 |
| 24 | 新增：Thomas, Data Centre Entanglements (2026) | Crossref（DOI 10.1093/9780197909331.001.0001，OUP 2026-06-22）＋ Oxford Academic 書頁 | 通過；非開放取用 |
| 25 | 林宏文《晶片島上的光芒》 | 博客來 0010960334 | 通過：早安財經，2023/07/01，ISBN 9786269569441 |
| 26 | 米勒《晶片戰爭》 | 博客來 0010949912 | 通過：天下雜誌，2023/03/01，譯者洪慧芳，ISBN 9789863988472（另有 2025 暢銷增訂版） |
| 27 | Hao《AI帝國》 | 博客來 0011068238 | 通過：堡壘文化，2026/11/25，譯者張綺容，ISBN 9786266529127 |
| 28 | 李開復《AI新世界（增訂版）》 | 博客來 0010823504 | 通過：天下文化，2019/05/30，ISBN 9789864796731（頁面未列譯者） |
| 29 | Crawford 中譯《人工智慧最後的祕密》 | 博客來 0010922230 | 通過：臉譜，2022/05/05，譯者呂奕欣，ISBN 9786263150997。中文書名和原文差很多，是同一本書 |
| 30 | Pitron《稀有金屬戰爭》 | 三民 007715673 | 通過：天下文化，2020/05/28，譯者蔡宗樺，ISBN 9789865535001 |
| 31 | 新增：Conway 中譯《供應鏈戰爭》 | 博客來 0010974663 | 通過：天下文化，2023/11/30，譯者譚天，ISBN 9786263555136 |
| 32 | 新增：史欽泰等《從邊緣到核心》 | 博客來 0011017145 | 通過：天下文化，2025/03/31，ISBN 9786264172516 |
| 33 | 新增：黃欽勇《決勝矽紀元》 | 博客來 0010978071 | 通過：天下雜誌，2024/01/04，ISBN 9789863989561 |

## 不收清單

| 書目 | 原因 |
|---|---|
| Kara《鈷藍》中譯本 | 博客來和三民都查不到台灣繁體版；只有中國簡體版《血鈷：剛果人的血液如何支撐我們的生活》（浙江人民出版社），不符合台灣出版的需求，所以不收 |
| Nathaniel Rich, *Cloudthief* (FSG, 2026) | 找資料中心相關書時查到，但它是以資料中心為背景的小說，不是非虛構讀物，所以不收 |
| Abraham《決戰元素週期表》（簡體中譯，四川人民 2018） | 只有簡體版，不在候選範圍內，只記錄 |

## 需人工核對（中文書）

| 書名 | 作者 | 出版社 | 年份 | 原因 |
|---|---|---|---|---|
| 矽說台灣：台灣半導體產業傳奇 | 張如心；潘文淵文教基金會 | 天下文化 | 2022/11/18 | 三民頁面（product 010957263）的「ISBN」欄是 4713510943281，這是 EAN 條碼，不是 978／979 開頭的 ISBN，無法比對 ISBN；博客來頁（0010942561）被暫時封鎖，打不開 |
