import json, sys
out = sys.argv[1]
R = []
def a(**k): R.append(k)

a(id="S6-T155", verdict="修正",
  outcome="由資料工作者擔任社群研究者，自訂問題並以 zine、紀錄片、漫畫、Podcast 等形式發表；涵蓋九國五大洲，由 DAIR 研究所、Weizenbaum 研究所與柏林工業大學支持（Data Workers' Inquiry 網站）；2024 年已舉辦線上系列活動（DAIR），確切啟動年份待查證。工作者從被研究者變成知識生產者。",
  remove_sources=[], add_sources=["https://www.dair-institute.org/projects/data-workers-inquiry/"],
  checked_urls=["https://data-workers.org/","https://www.dair-institute.org/projects/data-workers-inquiry/"],
  note="九國五大洲、社群研究者、形式均確認；網站與 DAIR 頁都沒有啟動日期，只能確認 2024 年已有活動，故保留啟動年份待查證並補上執行機構。")

a(id="S6-T156", verdict="修正",
  outcome="Remotasks 通知肯亞用戶自 2024 年 3 月 8 日起停止在當地運作（Citizen Digital 2024）；Rest of World 2024 年 3 月 28 日報導，Remotasks 一個月內已完全撤出肯亞、奈及利亞與巴基斯坦。前工作者記述支付平台 AirTM 自 2023 年 12 月起調查工作者的 Remotasks 收入、其後凍結帳戶，Remotasks 則於 2024 年 3 月 9 日永久關閉工作者帳號（Data Workers' Inquiry）。平台可隨時撤出，風險全落在工作者。",
  remove_sources=[], add_sources=["https://restofworld.org/2024/scale-ai-remotasks-banned-workers/"],
  checked_urls=["https://citizen.digital/tech/users-unable-to-access-popular-online-gig-site-remotasks-amid-reports-of-kenya-closure-n338360","https://data-workers.org/mophat/","https://restofworld.org/2024/scale-ai-remotasks-banned-workers/"],
  note="Rest of World 證實奈及利亞、巴基斯坦同遭撤出，去掉待查證；原文把 3 月 9 日關閉帳號寫成 AirTM，實為 Remotasks，AirTM 是 2023 年 12 月起調查、之後凍結，已改正。")

a(id="S6-T168", verdict="確認", remove_sources=[], add_sources=[],
  checked_urls=["https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm"],
  note="七部門、7 月 10 日簽署、8 月 15 日施行（第 24 條）、第 17 條安全評估與演算法備案、第 4 條社會主義核心價值觀，全部相符。")

a(id="S6-T171", verdict="修正",
  outcome="2024 年 2 月起 METI 與 NEDO 推動 GENIAC，替國內基礎模型開發者採購 GPU 算力、建置資料集並媒合使用企業，後續擴及機器人基礎模型與製造業資料。日本以政府代購算力方式扶植本土模型。",
  remove_sources=[], add_sources=[],
  checked_urls=["https://geniac.meti.go.jp/english/","https://oecd.ai/en/dashboards/policy-initiatives/geniac"],
  note="OECD.AI 記載 GENIAC 由 METI 於 2024 年 2 月啟動，去掉待查證；GENIAC 官網確認 METI/NEDO 主導、算力採購、資料集、媒合、機器人基礎模型與製造業資料。")

a(id="S6-T172", verdict="確認", remove_sources=[], add_sources=[],
  checked_urls=["https://www.cac.gov.cn/2025-01/08/c_1738034725920930.htm"],
  note="這次 WebFetch 打得開；2025 年 1 月 8 日公告，302 款、2024 年新增 238 款、105 款透過 API 在地方網信辦登記，全部相符。")

a(id="S6-T175", verdict="修正",
  outcome="2025 年 9 月 9 日 Mistral AI 完成 17 億歐元 C 輪募資，由荷蘭 ASML 領投（ASML 出資約 13 億歐元，待查證），投後估值 117 億歐元。歐洲唯一規模較大的基礎模型公司，由歐洲半導體設備龍頭出資，被視為降低對美中模型依賴的布局。",
  remove_sources=[], add_sources=[],
  checked_urls=["https://mistral.ai/fr/news/mistral-ai-raises-1-7-b-to-accelerate-technological-progress-with-ai"],
  note="日期、17 億歐元、ASML 領投、117 億歐元估值都確認；Mistral 新聞稿沒寫 ASML 出資金額，ASML 投資人關係頁回 403，13 億歐元標待查證。")

a(id="S6-T179", verdict="確認", remove_sources=[], add_sources=[],
  checked_urls=["https://www.sec.gov/Archives/edgar/data/1467373/000146737325000213/q4fy25earnings8-kexhibit.htm"],
  note="生成式 AI 新訂單全年 59 億美元（US$5.9 billion）、總新訂單 806 億美元（US$80.6 billion）、會計年度至 2025 年 8 月 31 日，全部相符。")

a(id="S6-T180", verdict="修正",
  outcome="聯發科 2023 年推出天璣 9300（待查證），2024 年 5 月 7 日發表天璣 9300+，宣稱手機端可跑 10–330 億參數模型，7B 模型每秒 22 token（廠商數據），支援 Llama 2／3、Gemini Nano、通義千問、文心（ERNIE-3.5-SE）、百川、零一萬物 Yi-Nano 等。台灣手機晶片商成為中美模型進入安卓手機的硬體通道。",
  remove_sources=[], add_sources=[],
  checked_urls=["https://www.mediatek.com/press-room/mediatek-boosts-flagship-smartphone-performance-with-dimensity-9300-soc"],
  note="來源其實是 2024 年 5 月 7 日的天璣 9300+ 新聞稿：1B–33B、7B 每秒 22 token、支援模型清單都確認；2023 年天璣 9300 的原始新聞稿網址 404，2023 年那部分標待查證。")

a(id="S6-T188", verdict="確認", remove_sources=[], add_sources=[],
  checked_urls=["https://www.anthropic.com/research/anthropic-economic-index-september-2025-report"],
  note="2025 年 9 月 15 日報告；以色列 7（即 7.0）、新加坡 4.57、澳洲 4.10、印尼 0.36、印度 0.27、奈及利亞 0.2；人均 GDP 高 1% 使用量約高 0.7%；指數以工作年齡人口占比為分母，全部相符。")

a(id="S6-T190", verdict="修正",
  outcome="IMF 2025 年 2 月工作論文（WP/25/43）：菲律賓約三分之一職業高度暴露於 AI，14% 工作屬高暴露、低互補而有被取代風險；BPO 是被取代風險工作比例最高的產業，約 170 萬人、2023 年營收 355 億美元，約七成需求來自北美。美國企業導入 AI 的衝擊會傳到海外客服據點。",
  remove_sources=["https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025043-print-pdf.pdf.md"],
  add_sources=["https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025043-print-pdf.pdf"],
  checked_urls=["https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025043-print-pdf.pdf"],
  note="原網址多了 .md 打不開，改用正確 PDF 網址並抽文字核對：三分之一、14%、170 萬人、355 億美元（US$35.5 billion）、北美 70% 都相符；論文說 BPO 是被取代風險工作比例最高的產業，措辭照論文調整。")

a(id="S6-T194", verdict="修正",
  outcome="ITU 2025 年 11 月：全球約四分之三人口（約 60 億人）上網，仍有 22 億人離線，其中 96% 在中低所得國家；高所得國上網率 94%、低所得國 23%。連網落差是生成式 AI 使用落差的前提。",
  remove_sources=[], add_sources=[],
  checked_urls=["https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-Facts-and-Figures.aspx"],
  note="新聞稿只寫「約四分之三」，沒有 74% 這個數字（統計頁網址 404），改成約四分之三；60 億、22 億、96%、94%、23% 都確認。")

a(id="S6-T196", verdict="確認", remove_sources=[],
  add_sources=["https://www.2020games.metro.tokyo.lg.jp/eng/taikaijyunbi/kanren/medal_project/index.html"],
  checked_urls=["https://www.tokyoupdates.metro.tokyo.lg.jp/en/post-277/","https://www.2020games.metro.tokyo.lg.jp/eng/taikaijyunbi/kanren/medal_project/index.html"],
  note="78,985 噸舊產品、600 多萬支手機（over 6 million）、約 5,000 面獎牌都確認；東京都頁面確認回收至 2019 年 3 月 31 日結束（都廳回收點自 2017 年 2 月起），補上作為期間來源。")

a(id="S6-T197", verdict="修正",
  outcome="2021 年 12 月宣布、預計 2022 年第一季完成：以 7.25 億美元現金取得 ITRenew 八成股權，其餘兩成三年內收購（全額估值至少 9.25 億美元，待查證）。ITRenew 向超大規模雲端業者收購汰役伺服器、翻新後約半價轉售，過去 12 個月營收逾 4.15 億美元。IT 資產處置（ITAD）成為資料中心的下游產業。",
  remove_sources=[], add_sources=[],
  checked_urls=["https://www.networkworld.com/article/3645490/iron-mountain-acquires-itrenew-in-sustainability-move.html"],
  note="7.25 億美元／八成、4.15 億美元營收、約半價轉售、預計 2022 年第一季完成都確認；9.25 億美元最低估值只在搜尋摘要看到，Iron Mountain、Business Wire、Nasdaq 新聞稿都打不開，標待查證。")

a(id="S6-T201", verdict="修正",
  outcome="2024 年 10 月 28 日論文估計生成式 AI（硬體分析以大型語言模型為對象）到 2030 年累計可能產生 120 萬至 500 萬噸電子廢棄物；零件翻新再利用可減少約 42%，綜合各項措施（含更有效率的晶片與演算法設計）最多減 86%。為粗估上限。",
  remove_sources=[], add_sources=[],
  checked_urls=["https://api.crossref.org/works/10.1038/s43588-024-00712-6","https://www.scientificamerican.com/article/generative-ai-could-generate-millions-more-tons-of-e-waste-by-2030/"],
  note="日期與 1.2–5 百萬公噸確認；Scientific American 說 42% 來自翻新再利用零件，不含延長使用，已改；作者之一 Asaf Tzachor 任職以色列 Reichman 大學，country 可考慮加 Israel（其他作者所屬機構未從開啟的來源確認，未改）。")

a(id="S6-T208", verdict="確認", remove_sources=[], add_sources=[],
  checked_urls=["https://www.wastedive.com/news/rare-earth-recycler-cyclic-materials-opens-first-us-facility-mesa-arizona/830058/"],
  note="這次打得開：多倫多公司、2026 年 9 月 9 日於 Mesa 開幕、年處理最高 2.5 萬公噸廢料、Mag-Xtract 磁鐵料送化工廠精煉為稀土氧化物，全部相符。")

a(id="S6-T211", verdict="修正",
  outcome="2010 年 9 月中國漁船與日本海上保安廳船艦相撞、船長被扣後，日本貿易商回報對日稀土出貨自 9 月 21 日起中斷，中國商務部否認有限制（AP 2010）。當時日本約進口中國稀土出貨的一半。對日出貨中斷超過兩個月，直到 11 月 29 日才有首批貨物抵日（Wharton 2010）。學者對這是政治報復還是全球配額削減仍有爭論（待查證），但此事成為稀土「武器化」的代表案例。",
  remove_sources=["https://phys.org/news/2010-09-traders-china-halts-rare-earth.amp","https://eastasiaforum.org/2013/08/18/did-china-really-ban-rare-earth-metals-exports-to-japan/"],
  add_sources=["https://phys.org/news/2010-09-traders-china-halts-rare-earth.html","https://knowledge.wharton.upenn.edu/article/a-chinese-wake-up-call-on-rare-earth-supplies/"],
  checked_urls=["https://phys.org/news/2010-09-traders-china-halts-rare-earth.html","https://knowledge.wharton.upenn.edu/article/a-chinese-wake-up-call-on-rare-earth-supplies/"],
  note="撞船、9 月 21 日中斷、中方否認、日本占約一半都由 phys.org/AP 確認；「約 9 月 29 日恢復」不成立，Wharton 指首批貨 11 月 29 日才到、中斷逾兩個月，已改；East Asia Forum 403、連 Wayback 也抓不到，學術爭論標待查證。")

a(id="S6-T213", verdict="修正",
  outcome="經產省 2019 年 7 月 1 日宣布、7 月 4 日起，日本對韓出口氟化聚醯亞胺、光阻、氟化氫改為個別許可，並啟動把韓國移出白名單（8 月）的程序。日方以出口管理信任受損為由，外界普遍將此連結到 2018 年韓國法院強徵工判決的爭議（Reuters 2019）。據韓國貿易協會資料，2019 年初南韓氟化氫 43.9%、光阻 91.9% 自日本進口（氟化聚醯亞胺約 94%，待查證）。韓國推動材料國產化；日本於 2023 年 3 月解除三項材料管制，2023 年 6 月 27 日內閣通過、7 月 21 日起恢復韓國白名單地位。",
  remove_sources=["https://www.japantimes.co.jp/news/2019/08/30/business/japan-exports-hydrogen-fluoride-south-korea/"],
  add_sources=["https://finance.yahoo.com/news/supply-chain-pain-south-korea-124356232.html","https://wccftech.com/semiconductor-import-south-korea-critical/"],
  checked_urls=["https://jiia.repo.nii.ac.jp/record/1100/files/20190717An%20Update%20of%20Licensing%20Policies%20and%20Procedures%20on%20Export%20Controls%20for%20South%20Korea.pdf","https://www.asiae.co.kr/en/article/2023062714541710537","https://finance.yahoo.com/news/supply-chain-pain-south-korea-124356232.html","https://wccftech.com/semiconductor-import-south-korea-critical/"],
  note="JIIA 確認 7/1 宣布、7/4 個別許可、三項材料與白名單程序；依賴度原寫 44/94/92%，只找到氟化氫 43.9%（1–5 月）與光阻 91.9%（wccftech 寫 1–4 月），氟化聚醯亞胺標待查證；Reuters 寫的是爭議起於強徵工判決，不是「韓方視為報復」，措辭已調整；恢復白名單是 7 月 21 日生效。Japan Times 403，移除。")

a(id="S6-T214", verdict="修正",
  outcome="2022 年由美國發起，成員包括澳洲、加拿大、愛沙尼亞、芬蘭、法國、德國、日本、韓國、瑞典、英國、美國與歐盟（IEA），後來擴大到 14 國加歐盟（RFF），協調關鍵礦產投資（後加入印度，待查證）。2026 年 2 月 4 日首屆關鍵礦產部長會議上，美國宣布以「資源地緣戰略交流論壇」（FORGE）作為 MSP 的後繼機制（Atlantic Council、RFF 2026）。",
  remove_sources=["https://en.wikipedia.org/wiki/Minerals_Security_Partnership"],
  add_sources=["https://www.rff.org/publications/issue-briefs/renewed-efforts-at-multilateralism-in-the-critical-minerals-sector/","https://www.atlanticcouncil.org/dispatches/us-critical-minerals-policy-goes-collaborative-with-forge/"],
  checked_urls=["https://www.iea.org/policies/16066-minerals-security-partnership","https://www.rff.org/publications/issue-briefs/renewed-efforts-at-multilateralism-in-the-critical-minerals-sector/","https://www.atlanticcouncil.org/dispatches/us-critical-minerals-policy-goes-collaborative-with-forge/"],
  note="IEA 確認 2022 年與成員名單（沒有月份）；FORGE 於 2026 年 2 月 4 日宣布為 MSP 後繼機制，由 Atlantic Council、RFF 確認，去掉待查證；6 月與印度加入沒有開啟的來源能確認，刪掉月份、印度保留待查證；國務院頁 403，Wikipedia 改為只當線索。")

a(id="S6-T216", verdict="修正",
  outcome="2023 年 8 月 1 日起，8 項鎵、6 項鍺物項出口須申請許可（商務部公告 2023 年第 23 號，7 月 3 日宣布），時間緊接荷蘭宣布限制先進晶片設備出口。據歐洲關鍵原料聯盟估計，中國約占全球鎵產量 80%、鍺約 60%（2023）。鎵是鋁土礦煉鋁、鍺是鋅精煉的副產品，用於化合物半導體（如氮化鎵）與光纖。",
  remove_sources=["https://www.npr.org/2023/07/04/1185940293/china-imposes-export-controls-on-two-metals-used-in-semiconductors-and-solar-pan"],
  add_sources=["https://www.opb.org/article/2023/07/04/china-imposes-export-controls-on-2-metals-used-in-semiconductors-and-solar-panels","https://www.aljazeera.com/news/2023/7/12/costlier-cars-why-chinas-gallium-germanium-export-curbs-matter"],
  checked_urls=["https://www.iea.org/policies/17893-announcement-on-the-implementation-of-export-control-of-items-related-to-gallium-and-germanium","https://www.opb.org/article/2023/07/04/china-imposes-export-controls-on-2-metals-used-in-semiconductors-and-solar-panels","https://www.aljazeera.com/news/2023/7/12/costlier-cars-why-chinas-gallium-germanium-export-curbs-matter"],
  note="8 月 1 日、8 項鎵／6 項鍺、第 23 號公告由 IEA 確認；95%／67% 找不到，OPB（NPR 稿）與 Al Jazeera 都引歐洲關鍵原料聯盟的 80%／60%，已改；荷蘭限制在前、副產品與用途確認。NPR 逾時，改用 OPB 轉載版。")

a(id="S6-T217", verdict="修正",
  outcome="經產省 2023 年 5 月 23 日公告、7 月 23 日生效，將清洗、成膜、熱處理、曝光、蝕刻、檢測等 23 項設備列為出口須個別許可的品項；公告未點名特定國家，但普遍被視為配合美荷限制對中國出口。東京威力科創 2024 年第三季營收約 46.9% 來自中國（待查證）。",
  remove_sources=["https://www.csis.org/analysis/csis-translation-updated-japanese-export-controls-high-performance-semiconductor"],
  add_sources=["https://www.digitimes.com/news/a20230523VL209.html"],
  checked_urls=["https://www.iea.org/policies/19951-export-controls-on-items-for-the-manufacturing-of-semiconductors","https://www.digitimes.com/news/a20230523VL209.html"],
  note="5 月 23 日、23 項與六大類由 IEA 確認，7 月 23 日生效與未點名國家由 DigiTimes 確認；原寫「適用所有目的地」不精確（搜尋線索指 42 個友好國家另有安排），改為未點名特定國家；東京威力科創 46.9% 未找到可開來源，標待查證；CSIS 頁 403。")

a(id="S6-T218", verdict="修正",
  outcome="2023 年 9 月 21 日生效；執委會 2022 年提案時目標動員逾 430 億歐元公私投資，歐盟為第一支柱 Chips for Europe 倡議出資 33 億歐元（會員國預期等額配合）。三支柱：Chips for Europe、供應安全、監測與危機應變。執委會稱已批准 19 件首創製造設施國家補助、合計 330 億歐元投資。",
  remove_sources=[],
  add_sources=["https://ec.europa.eu/commission/presscorner/api/documents?reference=IP/23/4518&language=en","https://ec.europa.eu/commission/presscorner/api/documents?reference=IP/22/729&language=en"],
  checked_urls=["https://digital-strategy.ec.europa.eu/en/factpages/chips-act","https://ec.europa.eu/commission/presscorner/api/documents?reference=IP/23/4518&language=en","https://ec.europa.eu/commission/presscorner/api/documents?reference=IP/22/729&language=en"],
  note="生效日、三支柱、19 件／330 億歐元由 factpage 確認；430 億歐元出自 2022 年提案新聞稿（IP/22/729），33 億歐元是 Chips for Europe 倡議的歐盟出資（IP/23/4518），不是整體預算，已調整。")

a(id="S6-T230", verdict="修正",
  outcome="剛果 2025 年 2 月 22 日以市場庫存過高為由暫停鈷出口（IEA），同年 10 月 16 日改行配額：2026 年全年 96,600 噸（基本配額 87,000 噸加戰略配額 9,600 噸，IEA）。2026 年 11 月底再度暫停出口，取代配額制。剛果占全球鈷礦產量七成以上，生產國用出口管制爭取定價權；手工礦工擔心收入受衝擊（TimesLIVE 2026）。",
  remove_sources=["https://www.spglobal.com/energy/en/news-research/latest-news/metals/112326-drc-temporarily-suspends-cobalt-exports"],
  add_sources=[],
  checked_urls=["https://www.iea.org/policies/28969-temporary-suspension-of-cobalt-export-from-the-democratic-republic-of-congo","https://www.iea.org/policies/29138-drc-arecoms-decision-no-0042025-cobalt-quota-system","https://www.timeslive.co.za/news/africa/2026-12-02-drc-artisanal-cobalt-miners-fear-deeper-hardship-as-export-ban-takes-effect/"],
  note="IEA 寫暫停理由是庫存過高，「價格跌至九年低點」沒有可開來源（S&P 被擋），已改；96,600 噸與 10 月 16 日確認；TimesLIVE 寫的是「70% 以上」而非四分之三，已改；11 月底暫停與礦工擔憂確認。")

a(id="S6-T231", verdict="修正",
  outcome="2025 年 4 月 4 日起，釤、釓、鋱、鏑、鎦、鈧、釔 7 種中重稀土及含這些元素的永磁材料出口需許可（公告 2025 年第 18 號），與中國同日宣布對美加徵 34% 關稅等反制措施一起推出，被視為對美國關稅的回應。4 月稀土出口月減 15.6%（Reuters）。2025 年 11 月中美停火後，中國暫停的是同年 10 月的擴大管制，4 月這項管制並未在暫停之列（Pillsbury 2025）。",
  remove_sources=["https://www.csis.org/analysis/consequences-chinas-new-rare-earths-export-restrictions"],
  add_sources=["https://www.zawya.com/en/world/china-and-asia-pacific/chinas-export-controls-see-april-rare-earth-shipments-tumble-on-month-dsb8ia0w","https://globaltradealert.org/state-act/91210","https://pillsburylaw.com/en/news-and-insights/china-suspends-export-controls-certain-critical-minerals-related-items.html"],
  checked_urls=["https://www.iea.org/policies/26796-export-controls-on-certain-medium-and-heavy-rare-earth-items","https://www.zawya.com/en/world/china-and-asia-pacific/chinas-export-controls-see-april-rare-earth-shipments-tumble-on-month-dsb8ia0w","https://globaltradealert.org/state-act/91210","https://pillsburylaw.com/en/news-and-insights/china-suspends-export-controls-certain-critical-minerals-related-items.html"],
  note="日期、7 種元素、磁鐵、第 18 號由 IEA 確認；15.6% 由 Reuters（Zawya）確認；「反制美國關稅」只能確認同日推出 34% 報復關稅（GTA），措辭已調整；Pillsbury 確認 11 月停火暫停的公告不含第 18 號；MOFCOM 英文頁連線重置、CSIS 403。")

a(id="S6-T233", verdict="修正",
  outcome="2025 年 5 月下旬 BIS 去函 EDA 三巨頭（Siemens 5 月 23 日、Synopsys 5 月 29 日），要求出口中國需許可；7 月 2 日作為中美稀土協議的一部分撤銷。Synopsys、Cadence 2024 會計年度中國營收約占 16%（9.895 億美元）與 12%（5.5 億美元）；Omdia 指三家 2024 年合占中國 EDA 市場 78%（待查證）。EDA 與稀土成為互換籌碼。",
  remove_sources=["https://omdia.tech.informa.com/om129004/china-semiconductor-market-brief--march-2025","https://www.tomshardware.com/tech-industry/semiconductors/white-house-lifts-chip-design-export-ban-on-china-in-exchange-for-rare-earth-materials-compromise-export-licences-for-eda-software-sales-no-longer-required"],
  add_sources=["https://networkworld.com/article/4016826/us-lets-china-buy-semiconductor-design-software-again-2.html","https://www.trendforce.com/news/2025/06/02/news-china-revenue-at-risk-as-u-s-curbs-slam-eda-giants-impact-on-synopsys-cadence-and-more/"],
  checked_urls=["https://news.siemens.com/en-us/siemens-eda-china-update","https://networkworld.com/article/4016826/us-lets-china-buy-semiconductor-design-software-again-2.html","https://www.trendforce.com/news/2025/06/02/news-china-revenue-at-risk-as-u-s-curbs-slam-eda-giants-impact-on-synopsys-cadence-and-more/"],
  note="5 月下旬去函、7 月 2 日撤銷、與稀土協議連動由 Network World 與 Siemens 確認；16%／12% 由 TrendForce 確認；Omdia 78% 頁 403、無其他來源，標待查證；Tom's Hardware 抓到的只有選單沒有內文，移除。")

a(id="S6-T234", verdict="修正",
  outcome="2025 年 4 月 9 日美國通知 NVIDIA，專為中國設計的 H20 出口需許可且無限期適用；AMD MI308 同樣受限，AMD 預估最多提列約 8 億美元。NVIDIA 原估提列 55 億美元，後實際為 45 億美元，另有 25 億美元 H20 營收無法出貨。同年 7 月美方表示將恢復審查許可，NVIDIA、AMD 隨即宣布準備恢復對中出貨。",
  remove_sources=["https://www.scmp.com/news/world/united-states-canada/article/3306680/nvidia-expects-us55-billion-hit-us-targets-chips-sent-china"],
  add_sources=["https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2026","https://techcrunch.com/2025/04/16/amd-takes-800m-charge-on-us-license-requirement-for-ai-chips","https://www.nbclosangeles.com/news/business/money-report/amd-to-resume-mi308-ai-chip-exports-to-china/3745344/?amp=1"],
  checked_urls=["https://techcrunch.com/2025/04/15/us-government-imposes-license-requirement-on-nvidia-h20-exports","https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2026","https://techcrunch.com/2025/04/16/amd-takes-800m-charge-on-us-license-requirement-for-ai-chips","https://www.nbclosangeles.com/news/business/money-report/amd-to-resume-mi308-ai-chip-exports-to-china/3745344/?amp=1"],
  note="無限期、55 億美元由 TechCrunch 確認，4 月 9 日、45 億、25 億由 NVIDIA 財報新聞稿確認，MI308 與 8 億美元由 TechCrunch 確認；「夏天改口允許出售」較精確是 7 月 15 日宣布恢復審查許可、廠商準備恢復出貨，已改；SCMP 403，移除。")

a(id="S6-T243", verdict="確認", remove_sources=[], add_sources=[],
  checked_urls=["https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm"],
  note="四部門（網信辦、工信部、公安部、廣電總局）、3 月 14 日公布（通知落款 3 月 7 日）、9 月 1 日施行、顯式與隱式標識，全部相符。")

with open(out, "w", encoding="utf-8") as f:
    for r in R:
        r = {k: r[k] for k in ["id","verdict","outcome","fields","remove_sources","add_sources","checked_urls","note"] if k in r}
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
from collections import Counter
print(len(R), Counter(r["verdict"] for r in R))
