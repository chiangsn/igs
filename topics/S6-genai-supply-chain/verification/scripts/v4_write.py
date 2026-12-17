import json,sys
ov=open(r"C:/research/IGS_course_development/topics/S6-genai-supply-chain/overview.md",encoding="utf-8").read()
U25="https://pubs.usgs.gov/periodicals/mcs2025/"
rows=[
dict(old="剛果民主共和國約占全球鈷礦 76%（2024 年 22 萬／29 萬噸，USGS 數字經二手轉引，原表待查證）。",
 new="剛果民主共和國約占全球鈷礦 76%（2024 年估計 22 萬／29 萬噸，USGS MCS 2025，https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-cobalt.pdf ）。",
 verdict="確認",checked_urls=[U25+"mcs2025-cobalt.pdf"],
 note="USGS MCS 2025 鈷章節：Congo (Kinshasa) 2024 年 220,000 噸、World total 290,000 噸，內文明寫 76%，印尼 10%。"),
dict(old="智利占比由 2010 年 34% 降到約 23%（USGS，經 2026 年 Malay Mail 轉引，https://malaymail.com/news/world/2026/10/22/global-copper-crisis-why-chiles-15-year-production-low-is-driving-up-tech-and-ev-costs/240181 ）。",
 new="智利占比由 2010 年約 34%（542 萬／1,590 萬噸，USGS MCS 2012，https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/copper/mcs-2012-coppe.pdf ）降到 2025 年約 23%（估計 530 萬／2,300 萬噸，USGS MCS 2026，https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf ）。",
 verdict="確認",checked_urls=["https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/copper/mcs-2012-coppe.pdf","https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf",U25+"mcs2025-copper.pdf"],
 note="由 USGS 原表自行計算：MCS 2012 智利 2010 年 5,420 千噸／全球 15,900 千噸 = 34.1%；MCS 2026 智利 2025 年估計 5,300／23,000 = 23.0%（2024 年修訂值 5,510／23,000 = 24%；MCS 2025 的 2024 值 5,300／23,000 = 23%）。改引 USGS 原表，不再經 Malay Mail 轉引。"),
dict(old="螢石 2025 年全球約 1,000 萬噸，中國約 600 萬噸、墨西哥與蒙古各約 150 萬噸（USGS MCS 2026，https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-fluorspar.pdf ，經搜尋摘要轉引）。",
 new="螢石 2025 年全球約 1,000 萬噸，中國約 600 萬噸、墨西哥與蒙古各約 150 萬噸（估計值，USGS MCS 2026，https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-fluorspar.pdf ）。",
 verdict="確認",checked_urls=["https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-fluorspar.pdf"],
 note="MCS 2026 螢石表（千噸）：2025 年 China 6,000、Mexico 1,500、Mongolia 1,500、World total 10,000；內文寫全球減 1% 至 1,000 萬噸。"),
dict(old="2024 年中國占全球初級鎵產量 99%（USGS MCS 2025，https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-gallium.pdf ，經搜尋摘要轉引；另有 2023 年 98% 的估計）",
 new="2024 年中國占全球初級（低純度）鎵產量 99%（USGS MCS 2025，https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-gallium.pdf ；2023 年為 98%，USGS MCS 2024，https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-gallium.pdf ）",
 verdict="確認",checked_urls=[U25+"mcs2025-gallium.pdf","https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-gallium.pdf","https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gallium.pdf"],
 note="MCS 2025 原文：China accounted for 99% of worldwide primary low-purity gallium production；MCS 2024 為 98%；MCS 2026（2025 年）仍為 99%。"),
dict(old="東京威力科創 2024 年第三季營收 46.9% 來自中國（https://www.trendforce.com/news/2024/02/16/news-overview-of-the-latest-financial-reports-from-the-top-five-equipment-giants-amid-the-intense-us-china-tech-war/ ，數字經搜尋摘要轉引）",
 new="東京威力科創 2024 會計年度第三季（2023 年 10–12 月）營收 4,636 億日圓，46.9% 來自中國（TrendForce 2024，https://www.trendforce.com/news/2024/02/16/news-overview-of-the-latest-financial-reports-from-the-top-five-equipment-giants-amid-the-intense-us-china-tech-war/ ）",
 verdict="修正",checked_urls=["https://www.trendforce.com/news/2024/02/16/news-overview-of-the-latest-financial-reports-from-the-top-five-equipment-giants-amid-the-intense-us-china-tech-war/"],
 note="TrendForce 原文：TEL posted 3Q24 revenues of ¥463.6B, with China accounting for 46.9%（圖表標 Q3 FY24）。TEL 會計年度止於 3 月，FY2024 Q3 即 2023 年 10–12 月，原句「2024 年第三季」會被誤讀為日曆年，故修正。TEL 官方 IR 頁未能打開（404），會計期間換算依 TEL 會計年度慣例。"),
dict(old="Ichor 在新加坡、馬來西亞設廠（https://ethercat.org/cn/members/members_387EC07BB8A64D818CC77E24B17F10B7.htm ，經搜尋摘要轉引）",
 new="Ichor 在新加坡、馬來西亞設有據點（https://www.ichorsystems.com/locations ）",
 verdict="修正",checked_urls=["https://ethercat.org/cn/members/members_387EC07BB8A64D818CC77E24B17F10B7.htm","https://www.ichorsystems.com/locations","https://ir.ichorsystems.com/"],
 note="ethercat.org 頁 403。改引 Ichor 官網據點頁：列有 Ichor Singapore（Singapore 738100）與 Ichor Malaysia（Shah Alam, Selangor）；官網只列據點未逐一寫明是否為製造廠，故改寫為「設有據點」。IR 首頁確認其業務為氣體與化學品輸送子系統。"),
dict(old="外包封測（OSAT）由台灣日月光居首（Gartner 估 19%，年份不詳，經 Wikipedia 轉引，待查證），其後為美國 Amkor（源自韓國）、中國長電科技等。",
 new="外包封測（OSAT）由台灣日月光居首，2024 年營收 185.4 億美元，占前十大封測廠合計營收（415.6 億美元）近 45%；其後為美國 Amkor（源自韓國，63.2 億美元）、中國長電科技（50 億美元）等（TrendForce 2025，https://www.trendforce.com/presscenter/news/20250513-12577.html ）。",
 verdict="修正",checked_urls=["https://www.trendforce.com/presscenter/news/20250513-12577.html"],
 note="Gartner 19% 找不到原文，刪除；改用 TrendForce 2024 年前十大 OSAT 排名。注意分母是前十大合計營收，不是全球封測市場，所以不能直接與 19% 比較。"),
dict(old="市佔估計差異很大：產業部落格稱中際旭創占 Nvidia 光模組採購過半；另一中文報導稱「龍頭中國廠」占 800G–1.6T 全球 23.4%（https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint）。這兩個數字都待查證。TrendForce 估 800G 以上出貨從 2025 年 2,400 萬個增至 2026 年約 6,300 萬個。",
 new="市佔沒有可核對的公開數字（常見的「中際旭創占 Nvidia 光模組採購過半」「龍頭中國廠占 800G–1.6T 全球 23.4%」都找不到原文，待查證；TechInsights 2026 年只稱中際旭創為高速光模組的主導供應商，https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint ）。TrendForce 估 800G 以上模組占全球光模組出貨的比重從 2024 年 19.5% 升到 2026 年逾 60%，並預期中際旭創與新易盛拿下 Google 800G 以上訂單近八成（2026，https://www.trendforce.com/presscenter/news/20260210-12919.html ）；AI 光模組市場由 2025 年 165 億美元增至 2026 年 260 億美元（TrendForce 2026，https://www.trendforce.com/presscenter/news/20260420-13017.html ）。",
 verdict="修正",checked_urls=["https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint","https://www.trendforce.com/presscenter/news/20260210-12919.html","https://www.trendforce.com/presscenter/news/20260420-13017.html"],
 note="TechInsights 頁沒有 23.4% 或任何市佔數字（細節在付費平台），「過半」說法無出處；TrendForce 新聞稿查無「2,400 萬→6,300 萬個」，改用 TrendForce 兩份新聞稿中可核對的比重與市場規模數字。原「2,400 萬→6,300 萬」刪除。"),
dict(old="前史是 ImageNet：2008–2010 年由 Mechanical Turk 工作者標註，資料集逾 1,400 萬張（https://en.wikipedia.org/wiki/ImageNet，待查證）。",
 new="前史是 ImageNet：李飛飛團隊透過 Amazon Mechanical Turk 以群眾外包標註，2009 年發表（Quartz 2017，https://web.archive.org/web/20231230074521/https://qz.com/1034972/the-data-that-changed-the-direction-of-ai-research-and-possibly-the-world ），資料集目前收錄 14,197,122 張圖、21,841 個類別（image-net.org，https://web.archive.org/web/20261026215639/https://www.image-net.org/about.php ）。",
 verdict="修正",checked_urls=["https://www.image-net.org/about.php","https://web.archive.org/web/20261026215639/https://www.image-net.org/about.php","https://qz.com/1034972/the-data-that-changed-the-direction-of-ai-research-and-possibly-the-world","https://web.archive.org/web/20231230074521/https://qz.com/1034972/the-data-that-changed-the-direction-of-ai-research-and-possibly-the-world"],
 note="image-net.org 連線逾時、qz.com 403，兩者都用 Wayback 封存版核對。Quartz 寫找到 MTurk 後兩年半完成首版、2009 年發表，沒有明寫 2008–2010 年，故刪去確切年份；1,400 萬張由官網 14,197,122 張確認。"),
dict(old="拉美的 LatamGPT 只找到官網，相關資料待查證。",
 new="拉美的 Latam-GPT 由智利國家人工智慧中心（CENIA）主導，2026 年 2 月發表，以 Meta 的 Llama 3.1 架構為基礎、約 700 億參數，主要以西班牙語和葡萄牙語訓練，首版在 Amazon Web Services 上開發，經費約 55 萬美元、主要來自拉丁美洲開發銀行（CAF）（Dawn 2026，https://www.dawn.com/news/1972511 ；Intellinews 2026，https://www.intellinews.com/chile-launches-latam-gpt-in-push-for-regional-ai-sovereignty-425563/ ）。",
 verdict="修正",checked_urls=["https://www.dawn.com/news/1972511","https://www.intellinews.com/chile-launches-latam-gpt-in-push-for-regional-ai-sovereignty-425563/","https://wtop.com/world/2026/02/chile-launches-open-source-ai-model-designed-for-latin-america/"],
 note="Dawn（2026-02-11）：CENIA、開源、AWS、55 萬美元（CAF 與 CENIA）、西葡語為主；Intellinews：700 億參數、Llama 3.1 架構。WTOP 轉載的 AP 稿 404。另有報導稱 2 月 10 日發表，Dawn 只寫「週二」。"),
dict(old="2025 年聯合國設立 AI 科學小組一事，本組沒有打開可核對的官方頁面，待查證。",
 new="2025 年 8 月 26 日，聯合國大會以第 79/325 號決議（共識通過）設立 40 名成員的「獨立國際 AI 科學小組」與「AI 治理全球對話」（https://www.un.org/independent-international-scientific-panel-ai/en/faq ）。",
 verdict="修正",checked_urls=["https://www.un.org/independent-international-scientific-panel-ai/en/faq","https://www.un.org/independent-international-scientific-panel-ai/en","https://press.un.org/en/2025/ga12709.doc.htm","https://www.un.org/global-digital-compact/en/ai"],
 note="UN 科學小組官網 FAQ：A/RES/79/325，2025-08-26 共識通過，40 名成員，同一決議設立 Global Dialogue on AI Governance。press.un.org 頁未載入、GDC 頁 403。"),
dict(old="蔡司產能直接限制 ASML 出貨量（ASML 2025 年報，經 https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output 轉引）",
 new="蔡司產能直接限制 ASML 出貨量（Tom's Hardware 2026 引述 ASML 2025 年報，https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output ；ASML 稱蔡司供應其全部鏡頭，https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain ）",
 verdict="無法確認",checked_urls=["https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output","https://www.asml.com/en/investors/annual-report/2025","https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain"],
 note="ASML 2025 年報頁 403，原文未能打開；Tom's Hardware（2026-07-26）副標確認「ASML's 2025 annual report stated that its lithography tool output is limited by Carl Zeiss SMT's capacity」。ASML 2023 專文稱 Zeiss supply all of ASML's lenses。改寫成明示轉引；原始年報仍待核。"),
]
for r in rows:
    c=ov.count(r["old"])
    if c!=1: print("NOT UNIQUE/FOUND",c,r["old"][:40]); sys.exit(1)
with open(r"C:/Users/shunn/AppData/Local/Temp/claude/s/431780844458/scratchpad/v4_overview.jsonl","w",encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(rows),"ok")
