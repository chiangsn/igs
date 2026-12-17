# readings_papers 核對紀錄（papers 組）

核對日期：2026-12-17。收錄 47 筆（期刊論文與預印本 16、報告 20、英文新聞與專題 4、中文報導 7）。網頁搜尋用了 17 次（上限 30）。
工作腳本在 `scratchpad/papers_work/`（cr.py＝Crossref、oa.py＝OpenAlex 摘要、ax.py＝arXiv API、pg.py／au.py／txt.py＝HTTP 取標題、meta、作者、日期與內文關鍵段落），重跑就能重做檢查。

## 各筆核對方法與結果（一行一筆）

### 期刊論文、會議論文、預印本
1. Gereffi, Humphrey & Sturgeon 2005：Crossref 10.1080/09692290500049805，標題、三位作者、年份、期刊（RIPE）相符；摘要取自 OpenAlex。通過。
2. Farrell & Newman 2019：Crossref 10.1162/isec_a_00351，相符（完整標題含副標 How Global Economic Networks Shape State Coercion）；摘要取自 Crossref。通過。
3. Couldry & Mejias 2019：Crossref 10.1177/1527476418796632，相符；摘要取自 Crossref。DOI 版標為 library，LSE eprints 有作者接受稿（公開取得）。通過。
4. Li, Yang, Islam & Ren 2023：arXiv API 2304.03271（v5），標題、作者、首次發布 2023-04-06 相符；摘要取自 arXiv。通過。
5. Longpre et al. 2024：arXiv API 2407.14933，相符（作者很多，CSV 列前三位加 et al.）。通過。
6. Shumailov et al. 2024：Crossref 10.1038/s41586-024-07566-y，Nature，六位作者相符；OpenAlex 標開放取得。通過。
7. Wang, Zhang, Tzachor & Chen 2024：Crossref 10.1038/s43588-024-00712-6，相符；摘要取自 OpenAlex。期刊版標 paywall（Research Square 有預印本）。通過。
8. Tubaro, Casilli et al. 2025：arXiv API 2502.06317，標題 The digital labour of artificial intelligence in Latin America…，六位作者、2025-02-10 相符。通過。
9. Strubell, Ganesh & McCallum 2019：Crossref 10.18653/v1/P19-1355（ACL 2019 論文集）相符；摘要取自 OpenAlex。通過。
10. Bender et al. 2021：Crossref 10.1145/3442188.3445922（FAccT 2021）相符；摘要取自 OpenAlex。通過。
11. Luccioni, Jernite & Strubell 2024：Crossref 10.1145/3630106.3658542，完整標題 Power Hungry Processing: Watts Driving the Cost of AI Deployment?，FAccT 2024 相符。通過。
12. Sastry et al. 2024：arXiv API 2402.08797，標題 Computing Power and the Governance of Artificial Intelligence（不是 "of AI"），19 位作者，CSV 列前三位加 et al.。通過。
13. Kaplan et al. 2020：arXiv API 2001.08361 相符。通過。
14. Hinton, Vinyals & Dean 2015：arXiv API 1503.02531 相符。通過。
15. Crawford & Joler 2018：HTTP 200 anatomyof.ai，頁面 meta 寫明 Kate Crawford and Vladan Joler (2018)。通過。
16. Baack 2024（**替代來源**，取代 Mozilla 報告，見不收清單）：Crossref 10.1145/3630106.3659033，A Critical Analysis of the Largest Source for Generative AI Training Data: Common Crawl，FAccT 2024；摘要取自 OpenAlex。通過。

### 報告
17. IEA Energy and AI：HTTP 200，標題、發布日 2025-04-10、授權 CC BY 4.0 都在頁面上。通過。
18. IEA Global Critical Minerals Outlook 2025：HTTP 200，發布日 2025-05-21。通過（頁面沒有具體數字，摘要只寫範圍）。
19. LBNL 2024 United States Data Center Energy Usage Report：eta.lbl.gov 回 403（Cloudflare），改用 eta-publications.lbl.gov 頁面（HTTP 200），作者、2024-12-19、LBNL-2001637、DOI 10.71468/P1WC7Q 相符。通過。
20. Global E-waste Monitor 2024：ewastemonitor.info HTTP 200，meta 日期 2024-03-20，6200 萬噸、22.3% 取自頁面；ITU 頁也是 200。作者寫機構（UNITAR; ITU），個別作者未核對。通過。
21. IMF WP/25/43：使用者給的線索標題（Generative AI…Philippine…）不對；實際標題是 Artificial Intelligence and the Philippine Labor Market: Mapping Occupational Exposure and Complementarity（Cucio & Hennig，2025-02-21）。imf.org 對腳本回 403，改用 IDEAS/RePEc 頁（HTTP 200）核對標題、日期、摘要。CSV 的網址用 IMF 官方頁（搜尋結果列出，瀏覽器應可開）。通過。
22. Fairwork Sama 2025：fairwork.oii.ox.ac.uk 出版頁 HTTP 200，標題 Fairwork AI Supply Chain Assessment: Sama 2025，3/10 分、肯亞與烏干達、22 項改變取自頁面。通過。
23. Fairwork Cloudwork Ratings 2023：fair.work 舊網址 404，改用 fairwork.oii.ox.ac.uk 出版頁（HTTP 200）與 OII 新聞稿（2023-07-20）。通過。
24. Microsoft Global AI adoption in 2025：microsoft.com 舊報告網址已轉到另一份「Global AI Diffusion Report」頁（2026 年 9 月版）。改用 Microsoft On the Issues 部落格頁（HTTP 200，2026-01-08，標題 Global AI adoption in 2025 — A widening digital divide），數字取自該頁。PDF（Microsoft-AI-Diffusion-Report-2025-H2.pdf）HTTP 200，未讀內文。通過。
25. Anthropic Economic Index 2025-09：HTTP 200，2025-09-15，頁面標題 Anthropic Economic Index report: Uneven geographic and enterprise AI adoption，作者六人。通過。
26. Stanford HAI AI Index 2025：HTTP 200（WebFetch 一次 ECONNRESET，第二次成功），三項重點取自頁面。通過。
27. ITU Facts and Figures 2025：HTTP 200，完整標題 Measuring digital development: Facts and Figures 2025；22 億人離線取自頁面；日期依新聞稿路徑推為 2025-11。通過。
28. GSMA SOMIC 2025：gsma.com/somic 2025 存檔頁 HTTP 200（WebFetch 被 403，Python 可連），數字取自 2025-09-09 新聞稿（HTTP 200）。通過。
29. BAN Brokers of Shame：線索的網址 404；ban.org/reports/brokers-of-shame（HTTP 200）與 2025-10-22 新聞稿（HTTP 200）核對，完整標題 Brokers of Shame: The New Tsunami of American e-Waste Exports to Asia。通過。
30. Global Witness Myanmar's poisoned mountains：HTTP 200。**年份是 2022（2022-08-09），不是線索寫的 2024**，CSV 照查到的寫 2022。通過。
31. USGS MCS 2025 Rare Earths：PDF HTTP 200（2 頁、726 KB，只在記憶體讀文字，沒有存檔）；作者 Daniel J. Cordier、2024 年產量數字取自內文。通過。
32. CSET The Semiconductor Supply Chain：HTTP 200，完整標題含副標 Assessing National Competitiveness，作者順序照頁面引用格式（Khan, Mann, Peterson），DOI 10.51593/20190016。通過。
33. SIA & BCG 2021：WebFetch 403，Python 可連（HTTP 200，2021-04-01），50 多個單點、75% 東亞等數字取自頁面。作者寫機構（個別作者未核對）。通過。
34. UNCTAD Digital Economy Report 2024：HTTP 200，2024-07-10，副標相符。通過。
35. UNCTAD Technology and Innovation Report 2025：HTTP 200，2025-04-07；出版頁沒有結論，數字取自 UNCTAD 新聞稿（HTTP 200）。通過。
36. ILO Working Paper 140（2025-05-20）：HTTP 200，八位作者取自頁面（線索的 2023 版沒有收，只收 2025 更新版）。通過。

### 新聞與專題（英文）
37. TIME（Billy Perrigo，2023-01-18）：HTTP 200，標題、作者、日期取自頁面。通過。
38. MIT Technology Review（Karen Hao，2022-04-20）：HTTP 200。網站有計次付費牆，標 paywall；頁面只列 Karen Hao，CSV 只寫她。通過。
39. Rest of World（Russell Brandom，2024-03-28）：HTTP 200，Scale AI's Remotasks is booting workers with no explanation。通過。
40. Kontinentalist（Nicole Lim，2026-05-11）：HTTP 200，Thirsty, Tired, Wired: Singapore, Johor, Batam and the data centre boom。通過。

### 中文報導（都打開網頁核對標題、作者、日期）
41. 報導者，【實際用電規模盤點】台灣資料中心用電壓力大？…，文字：黃浩珉、孫文臨，2026-04-20。通過。
42. 報導者，沙漠有一朵吸走水的雲──蘇郁心《雲過無雨》…，文字：孫文臨，2026-04-28。通過。
43. 中央社，台電推AI資料中心選址近電廠…，曾智怡，2025-12-16。通過。
44. 中央社，經部估AI資料中心帶動用電 未來10年電力需求年增2.5%，謝怡璇，2026-06-18。通過。
45. 中央社，熊本水資源逐漸減少 台積電等晶片業者設廠面臨考驗，2024-08-20，綜合外電報導、無具名記者（作者寫「中央社」）。通過。
46. 中央社，台積電拍板赴熊本設廠滿5年 日媒：利弊並存，楊惟敬，2026-10-12。通過。
47. 端傳媒，教會機器認識蘋果之後，縣城「寶媽」被 AI 拋棄，端傳媒編輯部，2026-08-31，會員付費文章（paywall），摘要依網頁開頭與導言。通過。

## 不收清單
- Mozilla Foundation 2024, Training Data for the Price of a Sandwich（Stefan Baack）：foundation.mozilla.org 對 Python 與 WebFetch 都斷線（ECONNRESET），沒辦法核對標題、日期。依規則不重試，改收同作者同研究的 FAccT 2024 論文（第 16 筆）。報告頁請使用者手動確認：https://foundation.mozilla.org/en/research/library/generative-ai-training-data/common-crawl/
- 端傳媒 2018 數據工廠裏的標記員：有找到、可核對（2018-05-22），但年份太舊，沒收。
- Sixth Tone, Behind China's AI Boom Are Computer Rooms Full of Rural Workers：頁面可連，但抓不到作者和日期，沒收。
- 天下雜誌：勤業眾信談 AI 資料中心電力的文章看起來是企業供稿，沒收。

## 需人工核對的中文書
無（這組只收報導，沒收中文書）。

## 其他問題
- 線索有三處和查到的不同，都照查到的寫：Global Witness 是 2022 年不是 2024；IMF WP/25/43 的標題是 "Artificial Intelligence…" 不是生成式 AI；Microsoft 報告的舊網址已轉到 2026 年的新版頁面。
- 被擋的網站（都沒有繞過）：eta.lbl.gov（403）、imf.org（403）、foundation.mozilla.org（連線被切斷）、semiconductors.org 與 gsma.com（WebFetch 403，但 Python 一般請求可連）。
- 讀到的網頁裡沒有給 AI 的指示文字。
