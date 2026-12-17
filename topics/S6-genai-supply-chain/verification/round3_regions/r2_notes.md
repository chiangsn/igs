# r2 補區域（拉丁美洲與加勒比海、北極）筆記

日期：2026-12-17。新增 16 筆（R2-01–R2-16）：拉美 13 筆、北極 3 筆。建檔腳本：`r2work/r2_build.py`；curl 下載檔在 `r2dl/`。

## 被擋或打不開的網址（未重試）

| 網址 | 原因 |
|---|---|
| https://www.gob.cl/litioporchile/ ；https://www.gob.cl/noticias/presidente-boric-anuncia-estrategia-nacional-del-litio/ | 403 |
| https://www.codelco.com/codelco-y-sqm-firman-acuerdo-de-asociacion ；https://www.codelco.com/en/prensa/2025/codelco-y-sqm-forman-novaandino-litio-la-sociedad-conjunta-para-el | 403 |
| https://www.nasdaq.com/articles/sqm-codelco-seal-landmark-lithium-joint-venture-salar-de-atacama | 逾時 |
| https://www.mining.com/web/brazils-only-rare-earth-producer-offers-us-stake-option-for-loan-deal ；https://www.mining.com/critical-metals-in-line-for-120m-us-loan-to-fund-greenland-rare-earth-project/ | 403 |
| https://www.miningweekly.com/article/us-dfc-backs-serra-verde-with-565m-for-rare-earths-expansion-2026-02-06 | 403 |
| https://pulitzercenter.org/stories/indigenous-group-protests-against-tiktok-data-center-brazil-portuguese | 403 |
| https://intercept.com.br/2025/09/17/moradores-se-mobilizam-contra-data-center-tiktok-ceara/ | 403 |
| https://www.business-humanrights.org/en/latest-news/brazil-tiktok-data-centre-project-raises-concerns-over-data-governance-environmental-impacts-and-indigenous-rights/ | 403 |
| https://ticotimes.net/2023/07/16/u-s-and-costa-rica-forge-semiconductor-partnership-for-global-growth | 307 轉址，未取得內文 |
| https://www.purdue.edu/newsroom/releases/2024/Q1/purdue-president-mung-chiang-joins-commerce-secretary-gina-raimondo-on-trip-to-costa-rica-to-advance-semiconductor-partnerships.html | 取得的是空殼頁，無內文 |
| https://www.bcentral.cl/documents/33528/7973224/Recuadro%20II.1%20IPoM%20Diciembre%202025.pdf/... （智利央行：AI 資料中心每年增加 30–50 萬噸銅需求） | Incapsula 防機器人頁，沒拿到 PDF |
| https://datacenterdynamics.com/en/analysis/icelands-ai-moment ；OECD Economic Surveys: Iceland 2025 電力章 | 403 |
| https://www.dfc.gov/media/press-releases/dfc-announces-465-million-loan-serra-verde-rare-earths-project-brazil | 404（網址是猜的） |
| https://www.imf.org/en/Publications/CR/Issues/2024/05/02/Anguilla-Staff-Concluding-Statement-of-the-2024-Discussion-548472 | 404（網址是猜的；改用 IMF 新聞文章） |

註：WebFetch 回 403 的網站，曾有一次改用 curl 下載（DCD、gcn、Irish Times）被 auto mode 擋下，之後沒有再用 curl 繞過 403；gcn 與 Irish Times 後來用 WebFetch 直接打開成功。

## 查證說明與限制

- R2-08 的 Toms Hardware 與 RVO（荷蘭企業局，2023 年 7 月）PDF 是用 curl 下載後抽文字核對（WebFetch 讀 Toms 只拿到選單）。
- R2-03 Cochilco PDF（33 頁）用 curl 下載後以 pypdf 抽文字核對。
- R2-02：智利「國家鋰戰略」（2023 年 4 月）政府頁被擋，outcome 未寫戰略發布日期，只寫 2024 年 5 月協議與 2025 年 12 月成立合資，並以 linked_ids 引用 S1-T034。持股比例未寫（打開的來源都沒有）。
- R2-01：來源只寫「戈亞斯州北部」，座標用 Minaçu 附近（-13.53, -48.22），Minaçu 只見於搜尋摘要，沒有寫進 outcome。
- R2-12：Gleaner 報導的 47.5% 是總理說法，記者算出的比例（2.17 億／5.95 億）約 36.5%，兩者不一致；outcome 寫明「總理稱」。
- R2-15：冰島 region 標為 Arctic（副北極，比照 S1 將挪威 Alta 歸 Arctic）；若網站要嚴格以北極圈界定，可改為 Europe。資料中心用電占比有兩個數字並列：2022 年約 6%（Irish Times）、產業估計 70 MW 約 3.5%（GCN 2026 年報導）。
- R2-16：國家欄填推動與出資的北歐國家（Sweden;Finland;Denmark;Norway），座標放在北極海（85, 0）作為路線示意；歐盟不寫進 country。
- R2-13：委內瑞拉資料標註已有 S6-T145，本筆是 2025 年三國比較研究（publication），以 linked_ids 連結。

## 找不到可開來源而沒收的線索

- 墨西哥近岸外包與 AI 伺服器（鴻海以外）：沒有找到可開的具體事件來源，未收。
- 智利央行估計 AI 資料中心每年增加 30–50 萬噸銅需求：PDF 被防機器人頁擋，未寫入；R2-03 改用 Cochilco 報告。
- 拉美／加勒比電子廢棄物的單一個案（例如特定傾倒地）：未查，改收 UNITAR 區域監測報告（R2-11）。
- 冰島 atNorth、Verne、Borealis 個別資料中心容量：DCD 被擋，未收。
- 智利國家資料中心計畫（Plan Nacional de Data Centers）：額度考量未查。

## WebSearch 用量

共 11 次（上限 25）。
