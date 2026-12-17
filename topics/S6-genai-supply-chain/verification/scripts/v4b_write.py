import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
OV=r"C:/research/IGS_course_development/topics/S6-genai-supply-chain/overview.md"
ov=open(OV,encoding="utf-8").read()
def span(s):
    i=ov.find(s); assert ov.count(s)==1,(s,ov.count(s)); j=ov.find("）",i+len(s)); return ov[i:j+1]
WB="http://web.archive.org/web/"
R=[]
def add(key,new,verdict,urls,note,old=None):
    o=old or span(key); R.append(dict(old=o,new=new if new is not None else o,verdict=verdict,checked_urls=urls,note=note))
# 1
add("另有 2023 年 98% 的估計），2023 年鍺約 67%（",
 "另有 2023 年 98% 的估計），中國約產全球 60% 的鍺（2023，Critical Raw Minerals Alliance 數字，經 NPR 報導，https://www.npr.org/2023/07/04/1185940293/china-imposes-export-controls-on-two-metals-used-in-semiconductors-and-solar-pan ）",
 "修正",["https://www.npr.org/2023/07/04/1185940293/china-imposes-export-controls-on-two-metals-used-in-semiconductors-and-solar-pan",WB+"20260925155829/https://www.npr.org/2023/07/04/1185940293/china-imposes-export-controls-on-two-metals-used-in-semiconductors-and-solar-pan"],
 "NPR 直連逾時，用 Wayback 版核對：原文為「China produces 60% of the world's germanium and 80% of the world's gallium, according to the Critical Raw Minerals Alliance」，沒有 67%。")
# 2
add("），太陽能級多晶矽最多 45% 來自新疆（美國勞工部 2021，",
 "），太陽能級多晶矽最多 45% 來自新疆（待查證；美國勞工部 2021 年把中國多晶矽列入強迫勞動清單，https://www.dol.gov/newsroom/releases/ILAB/ILAB20210624 ）",
 "無法確認",["https://www.dol.gov/newsroom/releases/ILAB/ILAB20210624",WB+"20260613063029/https://www.dol.gov/newsroom/releases/ILAB/ILAB20210624","https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2021/06/24/fact-sheet-new-u-s-government-actions-on-forced-labor-in-xinjiang/"],
 "DOL 新聞稿（直連 403，Wayback 版）只寫把新疆相關多晶矽列入清單，沒有 45% 這個數字；白宮 2021-06-24 事實清單也沒有。45% 常見於 Sheffield Hallam《In Broad Daylight》（2021），但官網頁 404 未能打開。")
# 3
add("2019 年日本對韓管制前，南韓氟化聚醯亞胺 94%、光阻 92% 依賴日本（",
 "2019 年日本對韓管制前，南韓光阻進口 91.9% 來自日本（2019 年 1–4 月，韓國貿易協會 KITA 數字，經 https://wccftech.com/semiconductor-import-south-korea-critical/ ），氟化聚醯亞胺約 94%（待查證）",
 "修正",["https://www.japantimes.co.jp/news/2019/08/30/business/japan-exports-hydrogen-fluoride-south-korea/",WB+"20240118003337/https://www.japantimes.co.jp/news/2019/08/30/business/japan-exports-hydrogen-fluoride-south-korea/","https://wccftech.com/semiconductor-import-south-korea-critical/","https://www.taipeitimes.com/News/biz/archives/2019/08/31/2003721424","https://lot.dhl.com/japan-south-korea-trade-row-triggers-rethink-of-supply-chains/"],
 "Japan Times（直連 403，Wayback 版）提到三種材料但沒有百分比。wccftech 引 KITA：光阻 91.9%（2019 年 1–4 月），氟化氫 43.9%；氟化聚醯亞胺的 94% 只在搜尋摘要中見於 DHL 頁，DHL 403 未能打開。")
# 4
add("一台 High-NA EUV 估約 3.8–4 億美元，一般 EUV 約 1.85 億美元（2024 媒體估計，",
 "一台 High-NA EUV 估約 3.8–4 億美元，約為一般（Low-NA）EUV 機台的兩倍（2024 媒體估計，https://www.tomshardware.com/tech-industry/intel-has-championed-high-na-euv-chipmaking-tools-but-costs-and-other-limitations-could-delay-industry-wide-adoption-report ）",
 "修正",["https://www.tomshardware.com/tech-industry/intel-has-championed-high-na-euv-chipmaking-tools-but-costs-and-other-limitations-could-delay-industry-wide-adoption-report",WB+"20261111030446/https://www.tomshardware.com/tech-industry/intel-has-championed-high-na-euv-chipmaking-tools-but-costs-and-other-limitations-could-delay-industry-wide-adoption-report"],
 "Wayback 版原文：EXE:5000 priced around $380 million – $400 million, roughly double that of its Low-NA Twinscan NXE predecessors。文中沒有 1.85 億美元，改寫為「約兩倍」。")
# 5
add("全球設備銷售 2024 年 1,171 億美元，中國以 496 億美元居首，中、韓、台合計 74%（SEMI 2025，",None,"確認",
 ["https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-surged-to-117-billion-dollars-in-2024-semi-reports",WB+"20261211130432/https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-surged-to-117-billion-dollars-in-2024-semi-reports"],
 "直連 403，Wayback 版（2025-04-09 新聞稿）：$117.1 billion；China ... $49.6 billion；China, Korea, and Taiwan ... 74%。")
# 6
add("北方華創 2024 年營收 298 億人民幣（年增 35.1%），排名全球第六，是唯一進入前十的中國廠（CINNO，",
 "北方華創 2024 年營收 298 億人民幣（年增 35.1%，公司業績快報，https://static.cninfo.com.cn/finalpage/2025-04-08/1223023086.pdf ），排名全球第六，是唯一進入前十的中國廠（CINNO，經 SCMP 2025 報導，https://www.scmp.com/tech/big-tech/article/3302104/chinas-naura-climbs-ranks-worlds-top-chipmaking-equipment-suppliers ）",
 "修正",["https://www.scmp.com/tech/big-tech/article/3302104/chinas-naura-climbs-ranks-worlds-top-chipmaking-equipment-suppliers",WB+"20260804004325/https://www.scmp.com/tech/big-tech/article/3302104/chinas-naura-climbs-ranks-worlds-top-chipmaking-equipment-suppliers","https://static.cninfo.com.cn/finalpage/2025-04-08/1223023086.pdf","https://m.thepaper.cn/newsDetail_forward_30298973"],
 "數字正確但出處要拆開：SCMP（Wayback）有第六名、唯一前十中國廠（CINNO），營收只寫預估增約 40%；298.38 億元、+35.14% 出自北方華創 2024 年度業績快報（巨潮資訊 PDF）。")
# 7
add("EDA 由美國 Synopsys、Cadence 與德國 Siemens EDA 三家主導，三家 2024 年合占中國 EDA 市場 78%，本土華大九天約 6%（Omdia 2025，",
 "EDA 由美國 Synopsys、Cadence 與德國 Siemens EDA 三家主導，三家 2024 年合占中國 EDA 市場 78%，本土華大九天約 6%（Omdia 2025，https://omdia.tech.informa.com/om129004/china-semiconductor-market-brief--march-2025 ，原頁被擋，數字僅見搜尋摘要，待查證；其他估計為三家逾八成、華大九天約 5–6%）",
 "無法確認",["https://omdia.tech.informa.com/om129004/china-semiconductor-market-brief--march-2025"],
 "Omdia 頁 403，Wayback 無存檔。搜尋摘要顯示 Omdia 原文確有 78% 與 6%，但無法打開核對；SCMP/TrendForce 另稱華大九天約 5%。")
# 8
add("台灣的 ASIC 設計服務公司世芯 2024 年營收 16.2 億美元、86% 來自北美（",
 "台灣的 ASIC 設計服務公司世芯 2024 年營收 16.2 億美元、86% 來自北美（公司新聞稿 2025-03-28，https://markets.financialcontent.com/postgazette/article/gnwcq-2025-3-28-alchip-technologies-sets-2024-financial-records ）",
 "確認",["https://www.streetinsider.com/Globe+Newswire/Alchip+Technologies+Sets+2024+Financial+Records/24563259.html","https://markets.financialcontent.com/postgazette/article/gnwcq-2025-3-28-alchip-technologies-sets-2024-financial-records"],
 "streetinsider 403；同一份 GlobeNewswire 新聞稿的轉載頁：record $1.62 billion（+65.4%），North America 86%（2023 年 63%）。建議換網址。")
# 9
add("各國以補助爭取設廠：美國《晶片法》給台積電亞利桑那最高 66 億美元，台積電在美投資承諾由 2025 年 1,650 億美元增至 2026 年 2,650 億美元（",
 "各國以補助爭取設廠：美國《晶片法》給台積電亞利桑那最高 66 億美元直接補助（2024，https://www.nist.gov/chips/tsmc-arizona-phoenix ），台積電在美投資承諾由 2025 年 1,650 億美元增至 2026 年 2,650 億美元（https://www.phoenix.gov/newsroom/ced-news/tsmc-announces-additional--100-billion-investment-in-arizona.html ）",
 "修正",["https://www.phoenix.gov/newsroom/ced-news/tsmc-announces-additional--100-billion-investment-in-arizona.html",WB+"20261208060813/https://www.phoenix.gov/newsroom/ced-news/tsmc-announces-additional--100-billion-investment-in-arizona.html","https://www.nist.gov/chips/tsmc-arizona-phoenix"],
 "鳳凰城頁（2026-07-16）：再投 1,000 億美元，總額達 2,650 億美元（推得先前 1,650 億）；66 億美元不在此頁，補 NIST CHIPS 頁（up to $6.6 billion in direct funding）。")
# 10
add("日本補助熊本兩廠約 1.2 兆日圓、Rapidus 累計 2.454 兆日圓（",
 "日本補助熊本兩廠約 1.2 兆日圓（一廠最多 4,760 億、二廠 7,320 億日圓，2024，https://www.digitimes.com/news/a20240226VL206.html ）、Rapidus 累計最多 2.454 兆日圓（2026，https://www.nippon.com/en/news/yjj2026041100344 ）",
 "修正",["https://www.nippon.com/en/news/yjj2026041100344",WB+"20260413044747/https://www.nippon.com/en/news/yjj2026041100344/","https://www.digitimes.com/news/a20240226VL206.html","https://focustaiwan.tw/business/202402240011"],
 "nippon.com 直連 404，Wayback 版（時事通信 2026-04-11）：cumulative state support for Rapidus since fiscal 2022 will total up to 2,454 billion yen；熊本補助不在此頁，補 DIGITIMES（引 Nikkei：一廠最多 4,760 億、二廠 7,320 億，合計約 1.208 兆日圓）。")
# 11
add("TrendForce 估 2024 年 AI 伺服器出貨約 165.5 萬台（",
 "TrendForce 估 2024 年全球伺服器出貨約 1,365 萬台，AI 伺服器約占 12.1%，約 165 萬台（https://iconnect007.com/article/139823/global-server-shipments-expected-to-increase-by-205-in-2024-with-ai-servers-accounting-for-around-121/139820/design）",
 "修正",["https://iconnect007.com/article/139823/global-server-shipments-expected-to-increase-by-205-in-2024-with-ai-servers-accounting-for-around-121/139820/design"],
 "原文只有總出貨 13.654 million 與 AI 伺服器占比約 12.1%，沒有台數；165 萬為 13.654M×12.1% 自行換算（約 165.2 萬），165.5 萬無出處。")
# 12
add("），再往墨西哥（鴻海瓜達拉哈拉，約 9 億美元）和美國德州（Nvidia 2025 年宣布，",
 "），再往墨西哥（鴻海瓜達拉哈拉 GB200 廠，2024 年宣布，https://mexiconewsdaily.com/business/foxconn-nvidia-mexico-superchip-plant ；投資額約 9 億美元為 Bloomberg 引述哈利斯科州長，待查證）和美國德州（Nvidia 2025 年宣布，https://blogs.nvidia.com/blog/nvidia-manufacture-american-made-ai-supercomputers-us/）",
 "修正",["https://blogs.nvidia.com/blog/nvidia-manufacture-american-made-ai-supercomputers-us/",WB+"20261210080452/https://blogs.nvidia.com/blog/nvidia-manufacture-american-made-ai-supercomputers-us/","https://mexiconewsdaily.com/business/foxconn-nvidia-mexico-superchip-plant","https://www.tomshardware.com/tech-industry/artificial-intelligence/foxconn-builds-mexico-plant-for-nvidia-as-chinese-decoupling-continues"],
 "NVIDIA 部落格只講德州（鴻海休士頓、緯創達拉斯），沒有墨西哥；Mexico News Daily 確認瓜達拉哈拉 GB200 廠（2024-10-08）但未揭露金額。9 億美元只見於 Bloomberg 付費文的搜尋摘要，其他報導為 4–5 億美元。")
# 13
add("PCB 方面，泰國 BOI 統計 2022 年到 2025 年中有逾 180 件 PCB 投資案，總額逾 2,000 億泰銖，申請者多為中國與台灣廠商，例如欣興、臻鼎、深南、勝宏（",
 "PCB 方面，泰國 BOI 統計 2022 年到 2025 年 6 月有 180 件 PCB 投資案，總額逾 2,000 億泰銖（Nation Thailand 2025，https://nationthailand.com/business/investment/40056642 ）；2022 年後不到三年，近 60 家中國與台灣 PCB 廠在泰國設廠，例如欣興、臻鼎、深南、勝宏（https://www.nationthailand.com/business/tech/40054942）",
 "修正",["https://www.nationthailand.com/business/tech/40054942","https://nationthailand.com/business/investment/40056642"],
 "原引的 40054942 沒有 BOI 統計，只寫近 60 家中台 PCB 廠設廠並點名四家；BOI 的 180 件、逾 2,000 億泰銖（2022 至 2025 年 6 月）在 40056642（2025-10-11），該文列的申請者來源為台、日、中、美、德、韓、港，不是「多為中台」。")
# 14
add("電源方面，台達與光寶是要角：台達泰國 2025 年 AI 相關產品占營收 42%（",
 "電源方面，台達與光寶是要角：台達泰國 AI 相關產品在 2025 年第二季占營收 42%，公司預估年底升至一半（https://www.japantimes.co.jp/business/2025/08/14/tech/thailand-delta-ai-boom）",
 "修正",["https://www.japantimes.co.jp/business/2025/08/14/tech/thailand-delta-ai-boom",WB+"20250907112653/https://www.japantimes.co.jp/business/2025/08/14/tech/thailand-delta-ai-boom/"],
 "直連 403，Wayback 版：AI-related products ... will account for half of Delta Thailand's sales by the end of the year, up from 42% in the latest quarter。42% 是單季（2025 年 8 月報導的最近一季），不是全年。")
# 15
add("另一中文報導稱「龍頭中國廠」占 800G–1.6T 全球 23.4%（",
 "另一中文報導稱「龍頭中國廠」占 800G–1.6T 全球 23.4%（原文未找到，待查證；https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint 無此數字）",
 "無法確認",["https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint"],
 "TechInsights 頁沒有 23.4% 或任何市佔數字（細節在付費平台），也不是中文報導；Wayback 無存檔。同句在上一批 v4_overview.jsonl 已有整段改寫版，兩者擇一套用。")
# 16
add("過去由電信聯盟出資，現在 Google、Meta、Microsoft、Amazon 控制約一半頻寬，並自建纜線，例如 2Africa（2020，37,000 公里，23 國）和 Waterworth（2025，50,000 公里，",
 "過去由電信聯盟出資，現在 Google、Meta、Microsoft、Amazon 控制約一半頻寬，並自建纜線，例如 2Africa（2020，37,000 公里，23 國，https://engineering.fb.com/2020/05/13/connectivity/2africa/ ）和 Waterworth（2025，50,000 公里，https://engineering.fb.com/2025/02/14/connectivity/project-waterworth-ai-subsea-infrastructure/）",
 "確認",["https://engineering.fb.com/2025/02/14/connectivity/project-waterworth-ai-subsea-infrastructure/","https://engineering.fb.com/2020/05/13/connectivity/2africa/"],
 "Waterworth 頁：over 50,000 km；2Africa 數字不在此頁，補 Meta 2020-05-13 原文：37,000 kilometers、23 countries。「約一半頻寬」本次未核。")
# 17
add("新加坡 2025 年起訴三人，指其騙購 Dell、美超微伺服器並轉運馬來西亞，交易額約 3.9 億美元（",
 "新加坡 2025 年起訴三人，指其騙購 Dell、美超微伺服器並轉運馬來西亞，交易額約 3.9 億美元（https://www.scmp.com/news/asia/southeast-asia/article/3300526/3-men-singapore-charged-over-nvidia-server-fraud-linked-china ；https://www.thestar.com.my/tech/tech-news/2025/03/13/singapore-prosecutors-say-us-server-fraud-case-involves-390-million-of-transactions ）",
 "確認",[WB+"20260618132415/https://www.scmp.com/news/asia/southeast-asia/article/3300526/3-men-singapore-charged-over-nvidia-server-fraud-linked-china","https://www.thestar.com.my/tech/tech-news/2025/03/13/singapore-prosecutors-say-us-server-fraud-case-involves-390-million-of-transactions","https://www.mha.gov.sg/media-room/newsroom/transcript-of-media-conference-with-mr-k-shanmugam-minister-for-home-affairs-and-minister-for-law-regarding-the-case-involving-the-three-men-who-were-charged-on-27-february-2025-for-fraud-by-false-representation/"],
 "SCMP（2025-02-28）只有起訴三人；3.9 億美元出自 2025-03-13 檢方在法庭的說法（The Star 轉 Reuters）；新加坡內政部逐字稿確認 Dell、Supermicro、運往馬來西亞、2025-02-27 起訴。")
# 18
add("Knight Frank 估 2026 年運轉中 1,110MW（",
 "Knight Frank《Data Centre Atlas 2026》估已上線 IT 容量 1,110MW（https://fortune.com/asia/2025/04/17/malaysia-ai-data-centers-johor/；https://techrepublic.com/article/news-data-center-johor-apac-malaysia/）",
 "確認",["https://fortune.com/asia/2025/04/17/malaysia-ai-data-centers-johor/","https://techrepublic.com/article/news-data-center-johor-apac-malaysia/",WB+"20261204053244/https://www.techrepublic.com/article/news-data-center-johor-apac-malaysia/"],
 "TechRepublic（直連 403，Wayback 版，2026-08）：Knight Frank puts Johor's live IT capacity at 1,110 MW（Data Centre Atlas 2026）；Fortune 支持前句 DC Byte 逾 1,500MW，沒有 1,110MW。")
# 19
add("柴油發電機的負擔留在當地：2024 年維吉尼亞有 177 張資料中心空污許可，勞登郡占 85 張（",None,"確認",
 ["https://virginiamercury.com/2024/11/13/virginia-environmental-regulators-make-info-on-data-center-operations-more-publicly-accessible/",WB+"20260830212119/https://virginiamercury.com/2024/11/13/virginia-environmental-regulators-make-info-on-data-center-operations-more-publicly-accessible/"],
 "直連 403，Wayback 版：The DEQ webpage lists 177 air permits as of Nov. 12 ... Loudoun County has 85 permits。")
# 20
add("全州備用發電機逾 13,500 台（",
 "全州備用發電機逾 13,500 台（2026，依 195 份空污許可申請統計，https://technical.ly/entrepreneurship/mapped-virginia-data-centers-thousands-of-backup-generators/）",
 "確認",["https://technical.ly/entrepreneurship/mapped-virginia-data-centers-thousands-of-backup-generators/",WB+"20261214211848/https://technical.ly/entrepreneurship/mapped-virginia-data-centers-thousands-of-backup-generators/"],
 "直連 403，Wayback 版（2026-09-16）：the state's more than 13,500 backup generators, according to 195 air permit applications；勞登郡約占一半。")
# 21
add("- LBNL（2024）：美國 2023 年 176TWh（占全國 4.4%），2028 年估 325–580TWh（6.7%–12%）（",
 "- LBNL（2024）：美國 2023 年 176TWh（占全國 4.4%），2028 年估 325–580TWh（6.7%–12%）（https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report ；https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers ）",
 "確認",["https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report","https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers"],
 "LBNL 出版頁只有摘要沒有數字；美國能源部新聞稿確認 176 TWh、4.4%、325–580 TWh、6.7%–12%。報告 PDF（escholarship）下載失敗。")
# 22
add("美國則回頭蓋天然氣電廠，例如路易斯安那為 Meta 新建約 2.3GW 燃氣電廠（",
 "美國則回頭蓋天然氣電廠，例如路易斯安那 Entergy 為 Meta 資料中心新建三座燃氣機組，合計約 2.2GW（2025，https://lailluminator.com/2025/08/20/entergy-meta/）",
 "修正",["https://lailluminator.com/2025/08/20/entergy-meta/",WB+"20261114155919/https://lailluminator.com/2025/08/20/entergy-meta/"],
 "Wayback 版原文：The three turbines dedicated to the Meta facility will have the capacity to generate 2,200 megawatts，沒有 2.3GW。")
# 23
add("2024 財年資本支出為 557 億美元（",
 "2024 財年購置不動產與設備的現金支出為 445 億美元（不含融資租賃，https://www.microsoft.com/en-us/investor/earnings/fy-2024-q4/press-release-webcast ；含融資租賃約 557 億美元的說法待查證；2025 財年計畫見 https://www.nbcnews.com/business/business-news/microsoft-expects-spend-80-billion-ai-enabled-data-centers-12-months-rcna186176 ）",
 "修正",["https://www.nbcnews.com/business/business-news/microsoft-expects-spend-80-billion-ai-enabled-data-centers-12-months-rcna186176","https://www.microsoft.com/en-us/investor/earnings/fy-2024-q4/press-release-webcast"],
 "NBC 文沒有 2024 財年資本支出（只有 2025 財年第一季 200 億美元含融資租賃）。微軟 FY24 Q4 財報：Additions to property and equipment 全年 $44,477 million；557 億應是含融資租賃的四季加總，未能打開原始數字。")
# 24
add("- 2024 年：約 2,000 億美元（Bloomberg，",None,"確認",
 ["https://www.bloomberg.com/news/articles/2024-11-01/tech-giants-are-set-to-spend-200-billion-this-year-chasing-ai",WB+"20260429021737/https://www.bloomberg.com/news/articles/2024-11-01/tech-giants-are-set-to-spend-200-billion-this-year-chasing-ai"],
 "直連 403，Wayback 版只能看到標題與副標：Tech Giants Are Set to Spend $200 Billion This Year Chasing AI（Amazon、Alphabet、Meta、Microsoft），內文付費。")
# 25
add("- 2025 年：逾 4,000 億美元（eMarketer，",
 "- 2025 年：3,640–4,000 億美元（Alphabet、Amazon、Apple、Meta、Microsoft 2025 會計年度預估，eMarketer 引 WSJ，https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout）",
 "修正",["https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout",WB+"20260430062831/https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout"],
 "Wayback 版（2025-08-05）：expect to spend between $364 billion and $400 billion ... in their 2025 fiscal years，而且是五家（含 Apple），不是「逾 4,000 億」。")
# 26
add("- 阿布達比：2024 年 3 月成立 MGX，穆巴達拉與 G42 為創始夥伴，目標數年內資產逾 1,000 億美元（",
 "- 阿布達比：2024 年 3 月成立 MGX，穆巴達拉與 G42 為創始夥伴（https://www.thenationalnews.com/business/technology/2024/03/11/abu-dhabi-sets-up-technology-investment-company-mgx-amid-ai-push），目標數年內資產逾 1,000 億美元（https://www.capitalbrief.com/briefing/abu-dhabi-unveils-ai-investment-firm-aims-to-surpass-us100b-aum-bdaa9571-a8f2-4773-ab87-0a13c057a452/ ）",
 "確認",["https://www.thenationalnews.com/business/technology/2024/03/11/abu-dhabi-sets-up-technology-investment-company-mgx-amid-ai-push","https://www.capitalbrief.com/briefing/abu-dhabi-unveils-ai-investment-firm-aims-to-surpass-us100b-aum-bdaa9571-a8f2-4773-ab87-0a13c057a452/"],
 "The National（2024-03-11）確認創始夥伴，但沒有 1,000 億目標；Capital Brief（2024-03-12）：hopes to exceed USD100 billion in AUM in the coming years（引 Bloomberg 消息來源）。")
# 27
add("- 沙烏地：PIF 2025 年 5 月成立 Humain，首期採購 1.8 萬顆 GB300，AMD 承諾 100 億美元合作（",
 "- 沙烏地：PIF 2025 年 5 月成立 Humain，首期採購 1.8 萬顆 GB300（https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia），並與 AMD 合作，雙方合計投資最高 100 億美元、五年內部署 500MW 算力（https://ir.amd.com/news-events/press-releases/detail/1250/amd-and-humain-form-strategic-10b-collaboration-to-advance-global-ai ）",
 "修正",["https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia","https://ir.amd.com/news-events/press-releases/detail/1250/amd-and-humain-form-strategic-10b-collaboration-to-advance-global-ai"],
 "NVIDIA 新聞稿（2025-05-13）：Humain 為 PIF 新子公司、首期 18,000 顆 GB300，沒有 AMD。AMD 新聞稿（2025-05-13）：the parties will invest up to $10B，是雙方合計，不是 AMD 單方承諾。")
# 28
add("招股書顯示微軟占 2024 年營收 62%，年底負債約 80 億美元（",
 "招股書顯示微軟占 2024 年營收 62%，負債約 79 億美元（https://techcrunch.com/2025/03/05/ahead-of-a-possible-4-billion-ipo-coreweaves-founders-already-pocketed-488-million ；上市資訊 https://www.axios.com/2025/03/28/coreweave-ipo ）",
 "修正",["https://www.axios.com/2025/03/28/coreweave-ipo",WB+"20260806194858/https://www.axios.com/2025/03/28/coreweave-ipo","https://techcrunch.com/2025/03/05/ahead-of-a-possible-4-billion-ipo-coreweaves-founders-already-pocketed-488-million","https://www.theregister.com/2025/03/04/coreweave_ipo/"],
 "Axios（直連 403，Wayback 版）只有上市募資 15 億美元，沒有 62% 與負債；TechCrunch：Microsoft 62% of 2024 revenue、roughly $7.9 billion in debt。S-1 原文未打開。")
# 29
add("雲端業者也把資料中心移到資產負債表外：2025 年 10 月 Meta 與 Blue Owl 合資，發行約 273 億美元債券興建 Hyperion，被稱為史上最大私募債（",
 "雲端業者也把資料中心移到資產負債表外：2025 年 10 月 Meta 與 Blue Owl 合資（Blue Owl 持 80%、Meta 20%），發債為約 270 億美元的 Hyperion 資料中心籌資，被稱為史上最大私募債（",
 "修正",["https://fortune.com/2025/10/31/metas-27-billion-bet-turns-ai-compute-into-wall-streets-hottest-new-investment/"],
 "Fortune（2025-10-31）：$27 billion data center、合資公司 Beignet（Blue Owl 80%／Meta 20%）、the largest private-debt offering ever；沒有 273 億美元這個數字（常見於 Bloomberg 報導，未打開）。old 只到句中左括號前，網址保留原樣。",
 old="雲端業者也把資料中心移到資產負債表外：2025 年 10 月 Meta 與 Blue Owl 合資，發行約 273 億美元債券興建 Hyperion，被稱為史上最大私募債（")
# 30
add("- 晶片許可：美國商務部 2025 年 11 月准 G42 與 Humain 各購相當 3.5 萬顆 GB300，阿聯承諾對美等額投資（",
 "- 晶片許可：美國商務部 2025 年 11 月 19 日准 G42 與 Humain 各購最多相當 3.5 萬顆 GB300（https://commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports）；阿聯承諾對美等額投資一事不在該聲明中，待查證",
 "修正",["https://commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports",WB+"20260206194152/https://www.commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports"],
 "直連 403，Wayback 版（2025-11-19）：Both companies are receiving approvals to purchase the equivalent of up to 35,000 Nvidia Blackwell chips (GB300s)；聲明沒有提阿聯對美投資承諾。")
# 31
add("）、Wiley 4,400 萬美元（2024，",None,"確認",
 ["https://thebookseller.com/news/wiley-set-to-earn-44m-from-ai-rights-deals-confirms-no-opt-out-for-authors",WB+"20261116161256/https://www.thebookseller.com/news/wiley-set-to-earn-44m-from-ai-rights-deals-confirms-no-opt-out-for-authors"],
 "Wayback 版標題：Wiley set to earn $44m from AI rights deals（2024-08-30）。")
# 32
add("來源有三條：一是影子圖書館（LibGen、Z-Library、Anna's Archive、Books3），Books3 約 19.6 萬本（2023，",None,"確認",
 ["https://gizmodo.com/anti-piracy-group-takes-ai-training-dataset-books3-off-1850743763"],
 "Gizmodo（2023-08-18）：196,640 books all in plain .txt format。")
# 33
add("之後形成按分鐘計價的授權市場：未公開素材每分鐘 1–4 美元，Troveo 等中介已付創作者逾 500 萬美元（2025，",None,"確認",
 ["https://www.thestar.com.my/tech/tech-news/2025/01/13/youtubers-are-selling-their-unused-video-footage-to-ai-companies"],
 "The Star（2025-01-13，轉 Bloomberg）：US$1 to US$4 per minute；Troveo has paid out over US$5mil。")
# 34
add("市場規模估計 2024 年約 32 億美元，Surge AI、Scale AI、TELUS International、Appen、Lionbridge 合計 2025 年約佔 59%（GMI，",
 "市場規模估計 2024 年約 32 億美元，Google、NVIDIA、Microsoft、IBM、AWS、CloudFactory、Lionbridge 七家合占約 31%（GMI 2025，https://www.gminsights.com/industry-analysis/ai-training-dataset-market；其他機構定義不同，數字差距大）",
 "修正",["https://www.gminsights.com/industry-analysis/ai-training-dataset-market",WB+"20260616223251/https://www.gminsights.com/industry-analysis/ai-training-dataset-market"],
 "Wayback 版（GMI 2025 年 5 月報告頁）：USD 3.2 billion in 2024；Top 7 companies ... Google, NVIDIA, Microsoft, IBM, AWS, CloudFactory, and Lionbridge AI around 31% in 2024。頁面沒有 Surge AI，也沒有 59%（可能是網頁改版前的版本，無法核對）。")
# 35
add("開放端則以 Hugging Face 為中心，2026-12-17 列有 1,187,603 個資料集（",
 "開放端則以 Hugging Face 為中心，2026 年 12 月列有約 118.8 萬個資料集（https://huggingface.co/datasets）",
 "確認",["https://huggingface.co/datasets"],
 "即時數字會變：2026-12-17 本組打開時為 1,187,696，與原句 1,187,603 只差幾十筆；建議改寫成約數。")
# 36
add("）、阿聯 Jais（3,950 億 token 中阿拉伯語 1,160 億，並用機器翻譯補足，2023，",
 "）、阿聯 Jais（3,950 億 token 中阿拉伯語 1,160 億，並用機器翻譯補足，2023，https://www.cerebras.ai/press-release/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception ；機器翻譯見技術報告 https://arxiv.org/abs/2308.16149 ）",
 "確認",["https://www.cerebras.ai/press-release/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception","https://arxiv.org/abs/2308.16149","https://arxiv.org/pdf/2308.16149v1"],
 "Cerebras 新聞稿：395-billion-token dataset、116 billion Arabic tokens、279 billion English；機器翻譯不在新聞稿，技術報告寫 we also translate English content to Arabic using an in-house machine translation system。")
# 37
add("2018 年中約 20 萬委內瑞拉人註冊標註平台，Remotasks 稱委國時薪平均略高於 0.9 美元（",
 "2018 年中估計約 20 萬委內瑞拉人註冊 Hive Micro 與 Spare5 兩個標註平台，Scale（Remotasks 母公司）稱委國工作者時薪平均略高於 0.9 美元（記者自己試做兩小時只賺 0.11 美元）（",
 "修正",["https://www.technologyreview.com/2022/04/20/1050392/ai-industry-appen-scale-data-labels/"],
 "MIT Technology Review（2022）：an estimated 200,000 Venezuelans had registered for Hive Micro and Spare5（引 Florian Alexander Schmidt 研究）；Scale 營運副總稱 a little more than 90 cents an hour。數字對，但主體要寫清楚。old 只到左括號，網址保留。",
 old="2018 年中約 20 萬委內瑞拉人註冊標註平台，Remotasks 稱委國時薪平均略高於 0.9 美元（")
# 38
add("價值集中在平台：Meta 2025 年以 143 億美元買下 Scale 49% 股份、估值逾 290 億美元（",
 "價值集中在平台：Meta 2025 年以 143 億美元買下 Scale 49% 無表決權股份（https://www.deeplearning.ai/the-batch/meta-invests-14-3-billion-in-scale-ai-hires-ceo-alexandr-wang ），估值逾 290 億美元（",
 "修正",["https://scale.com/blog/scale-ai-announces-next-phase-of-company-evolution","https://www.deeplearning.ai/the-batch/meta-invests-14-3-billion-in-scale-ai-hires-ceo-alexandr-wang"],
 "Scale 官方部落格（2025-06-12）只寫 values Scale at over $29 billion，沒有金額與持股比；143 億美元、49%（無表決權）見 The Batch。old 只到左括號，原 Scale 網址保留在後。",
 old="價值集中在平台：Meta 2025 年以 143 億美元買下 Scale 49% 股份、估值逾 290 億美元（")
# 39
add("Surge AI 據 Bloomberg 2024 年營收約 12 億美元，2025 年估值報導介於 150 億至 250 億美元以上（",None,"確認",
 ["https://dealroom.co/charts/surge-ai-deep-dive"],
 "Dealroom：About $1.2B for the year, reported by Bloomberg；Reuters 報導估值 above $15B、Bloomberg 報導 $25B or more（皆為洽談中，非完成輪次）。")
# 40
add("歐洲以法國 Mistral 為主，2025 年 9 月募得 17 億歐元，由 ASML 領投，估值 117 億歐元（",None,"確認",
 ["https://mistral.ai/fr/news/mistral-ai-raises-1-7-b-to-accelerate-technological-progress-with-ai"],
 "Mistral 官方法文新聞稿（2025-09-09）：1,7 Md€ Series C、ASML 領投、post-money 11,7 Md€。自動比對未中應是法文數字格式。")
# 41
add("企業導入 AI 常需要顧問與系統整合商：Accenture 2025 會計年度的生成式 AI 新訂單達 59 億美元，約占總新訂單 806 億美元的 7%（",None,"確認",
 ["https://www.sec.gov/Archives/edgar/data/1467373/000146737325000213/q4fy25earnings8-kexhibit.htm",WB+"20261208080116/https://www.sec.gov/Archives/edgar/data/1467373/000146737325000213/q4fy25earnings8-kexhibit.htm"],
 "Wayback 版 8-K 附件：New bookings ... $80.6 billion for the year；Generative AI new bookings ... $5.9 billion for the year。7% 為自算（5.9/80.6=7.3%）。")
# 42
add("截至 2024 年底，共有 302 款生成式 AI 服務完成國家備案（其中 2024 年新增 238 款），另有 105 款應用在地方登記（",None,"確認",
 ["https://www.cac.gov.cn/2025-01/08/c_1738034725920930.htm"],
 "網信辦公告：截至 2024 年 12 月 31 日共 302 款完成備案，2024 年新增 238 款；105 款應用或功能在地方網信辦完成登記。")
# 43
add("台灣聯發科在 2024 年 5 月推出天璣 9300+，宣稱手機上可以跑 70 億參數模型，支援 Llama、Gemini Nano、通義千問、文心等模型（廠商數據）（",None,"確認",
 ["https://www.mediatek.com/press-room/mediatek-boosts-flagship-smartphone-performance-with-dimensity-9300-soc",WB+"20260716050116/https://www.mediatek.com/press-room/mediatek-boosts-flagship-smartphone-performance-with-dimensity-9300-soc"],
 "Wayback 版（2024-05-07）：run LLMs with seven billion parameters at 22 tokens per second；支援 Llama 2/3、Gemini Nano、Qwen、ERNIE-3.5-SE 等。自動比對未中是因原文寫 seven billion。")
# 44
add("歐盟晶片法案在 2023 年 9 月 21 日生效，目標是動員超過 430 億歐元的投資（",
 "歐盟晶片法案在 2023 年 9 月 21 日生效，預計帶動逾 430 億歐元的公共投資（https://digital-strategy.ec.europa.eu/en/factpages/chips-act ，2024 年版；2026 年版改稱已帶動逾 800 億歐元已宣布或規劃中的投資，https://digital-strategy.ec.europa.eu/en/policies/european-chips-act ）",
 "修正",["https://digital-strategy.ec.europa.eu/en/factpages/chips-act",WB+"20240821052321/https://digital-strategy.ec.europa.eu/en/factpages/chips-act",WB+"20261209062510/https://digital-strategy.ec.europa.eu/en/factpages/chips-act","https://digital-strategy.ec.europa.eu/en/policies/european-chips-act"],
 "目前的 factpage 有 21 September 2023 生效但已沒有 430 億；2024-08 Wayback 版：The Chips Act should result in public investments of more than €43 billion。政策頁現寫 mobilise more than €80 billion in announced or planned investments。")
# 45 line 64
add("ASML 稱供應商製造其機台物料成本約 80%（2023，",
 "ASML 稱供應商製造其機台物料成本約 80%（2023，https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain ），供應商家數約 5,000 家（待查證）；荷蘭 VDL ETG 與 ASML 合作數十年，為其設計製造晶圓傳送等模組（https://www.vdletg.com/en/markets/semiconductor-industry ）。",
 "修正",["https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain","https://www.techzine.eu/news/infrastructure/133009/asml-chain-moves-en-masse-to-southeast-asia-a-sign-of-things-to-come","https://www.asml.com/en/company/sustainability/responsible-supply-chain","https://www.vdletg.com/en/markets/semiconductor-industry","https://www.asml.com/en/news/stories/2024/working-together-growing-together"],
 "80% 已確認。5,000 家在 ASML 2023 專文、Techzine、ASML 供應鏈頁都找不到，維持待查證。「VDL 是最重要的機電模組供應商」無來源支持；VDL ETG 官網只寫與一家微影設備商合作數十年、共同設計製造模組（含 Wafer Handler），ASML 2024 專文（據搜尋摘要稱 VDL 為最大供應商之一）404。",
 old="ASML 稱供應商製造其機台物料成本約 80%（2023，https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain ），供應商與夥伴約 5,000 家，荷蘭 VDL 是最重要的機電模組供應商。")
for r in R:
    assert ov.count(r["old"])==1,(ov.count(r["old"]),r["old"][:50])
from collections import Counter
print(len(R),Counter(r["verdict"] for r in R))
with open(r"C:/Users/shunn/AppData/Local/Temp/claude/s/431780844458/scratchpad/v4b_overview.jsonl","w",encoding="utf-8") as f:
    for r in R: f.write(json.dumps(r,ensure_ascii=False)+"\n")
