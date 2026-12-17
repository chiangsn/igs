import csv, json, sys
OUT = r"C:\Users\shunn\AppData\Local\Temp\claude\s\431780844458\scratchpad"
F = ["id","year_start","year_end","region","country","lat","lon","name","type","issue","actors","outcome","linked_ids","sources"]
SA, OC = "South Asia", "Oceania & Pacific"
rows = []  # (fields..., code, overview_text)
def add(ys, ye, reg, ctry, lat, lon, name, typ, issue, actors, outcome, linked, sources, code, ov):
    rows.append(dict(zip(F[1:], [ys, ye, reg, ctry, lat, lon, name, typ, issue, actors, outcome, linked, " ; ".join(sources)])) | {"_code": code, "_ov": ov})

# ---------- South Asia ----------
add("2023","2026",SA,"India;United States","22.99","72.38",
 "美光在古吉拉特 Sanand 建封測廠 (Micron assembly and test facility in Sanand, Gujarat)","program",
 "chips;advanced packaging;memory;atmp;india;subsidies",
 "Micron；印度中央政府（Modified ATMP Scheme）；古吉拉特邦政府",
 "2023 年 6 月 22 日美光宣布投資最多 8.25 億美元在古吉拉特 Sanand 建 DRAM 與 NAND 封裝測試廠，中央政府補助總成本 50%、邦政府再給 20%，兩期合計最多 27.5 億美元，最多創造 5,000 個直接職缺。印度以高額補貼承接記憶體鏈中勞力與土地密集的後段封測，前段晶圓製造仍在美國與東亞。",
 "S6-T225",
 ["https://deshgujarat.com/2023/06/22/micron-technology-announces-825-million-investment-for-semiconductor-facility-in-gujarat"],
 "C6","印度以政府補貼七成的方式吸引美光在古吉拉特 Sanand 建記憶體封測廠，美光出資最多 8.25 億美元、兩期總額最多 27.5 億美元（2023，https://deshgujarat.com/2023/06/22/micron-technology-announces-825-million-investment-for-semiconductor-facility-in-gujarat）。")

add("2025","2025",SA,"India;United States","28.61","77.21",
 "IndiaAI 補貼 GPU 運算池上線 (IndiaAI subsidised GPU compute pool and portal)","program",
 "capital;gpu cloud;compute subsidy;india;sovereign ai",
 "印度電子資訊科技部（MeitY）；IndiaAI Mission；Yotta；E2E Networks；Jio Platforms；Tata Communications；CtrlS 等十家業者",
 "2025 年 1 月印度公布經招標取得 18,693 顆 GPU（其中 NVIDIA H100 12,896 顆、H200 1,480 顆），由 Yotta、E2E、Jio 等十家本地業者提供，政府補貼約 40%；3 月運算入口網站上線，部長宣稱每 GPU 小時 67 盧比。印度不自建大型叢集，而是向本地資料中心業者租用美國晶片，補貼落在本地 GPU 雲業者。",
 "S6-T169",
 ["https://egov.eletsonline.com/2025/01/india-to-deploy-18693-gpus-for-ai-development-offering-up-to-47-percent-discounts/",
  "https://analyticsindiamag.com/ai-news-updates/india-will-provide-the-cheapest-compute-facilities-in-the-world-at-rs67-per-gpu-hour-it-minister-ashwini-vaishnaw"],
 "G3","IndiaAI Mission 透過招標向十家本地業者租用 18,693 顆 GPU（多為 NVIDIA H100），以約 40% 補貼壓低使用價格（2025，https://analyticsindiamag.com/ai-news-updates/india-will-provide-the-cheapest-compute-facilities-in-the-world-at-rs67-per-gpu-hour-it-minister-ashwini-vaishnaw）。")

add("2025","2025",SA,"India","28.61","77.21",
 "印度燒結稀土永磁製造補助計畫 (Scheme to Promote Manufacturing of Sintered Rare Earth Permanent Magnets)","policy",
 "materials;rare earths;permanent magnets;india;import dependence",
 "印度內閣；重工業部",
 "2025 年 11 月 26 日印度內閣核准 7,280 億盧比（7,280 crore）補助計畫，目標建立每年 6,000 公噸的整合式稀土永磁產能，以全球競標選五家業者，為期七年。印度稀土磁鐵需求主要靠進口、預計 2030 年倍增，計畫試圖把氧化物到磁鐵的中游加工留在國內。",
 "S6-T011",
 ["https://www.newsonair.gov.in/cabinet-approves-rare-earth-magnet-manufacturing-scheme"],
 "A2","印度 2025 年核准 7,280 crore 盧比補助，目標每年 6,000 公噸稀土永磁產能，以降低對進口磁鐵的依賴（2025，https://www.newsonair.gov.in/cabinet-approves-rare-earth-magnet-manufacturing-scheme）。")

add("2025","2026",SA,"India","19.08","72.88",
 "塔塔顧問服務裁員約 12,000 人 (TCS to cut about 12,000 jobs)","other",
 "consumer;it services;outsourcing;layoffs;india",
 "Tata Consultancy Services（TCS）",
 "2025 年 7 月 TCS 宣布在 2026 財年裁減全球約 2% 人力、約 12,200 人（總員工約 61.3 萬），主要是中高階主管，公司稱是因應 AI 部署與新市場的轉型；同時客戶延後決策、要求新合約降價 20–30%。以人力計價的印度 IT 外包模式（產業約 2,830 億美元）成為 GenAI 最直接的受衝擊產業之一。",
 "",
 ["https://gulfnews.com/business/markets/indias-tata-consultancy-services-to-cut-12000-jobs-1.500212931"],
 "K3","印度最大 IT 服務商 TCS 2025 年宣布裁員約 12,200 人（約 2% 人力），以人力計價的外包模式受 AI 與客戶壓價衝擊（2025，https://gulfnews.com/business/markets/indias-tata-consultancy-services-to-cut-12000-jobs-1.500212931）。")

add("2024","2024",SA,"India;United States","12.97","77.59",
 "Karya 付費農村工作者製作印度語言 AI 資料 (Karya pays rural Indians to build local-language AI datasets)","institution",
 "labor;data labeling;local languages;fair pay;india",
 "Karya（班加羅爾非營利組織）；Manu Chopra；Microsoft",
 "Karya 讓印度農村工作者用手機以母語（如馬拉地語）朗讀、轉寫與驗證資料，時薪約 5 美元、遠高於最低工資，資料轉售時工作者另得權利金；至 2024 年 2 月已有逾 3 萬人參與，分布 28 邦中的 24 邦，Microsoft 為主要客戶。這是標註勞動中少數把轉售價值分回給資料生產者的設計。",
 "S6-T106",
 ["https://news.microsoft.com/source/asia/features/village-by-village-creating-the-building-blocks-for-ai-tools-with-work-that-also-educates/"],
 "I1","Karya 付印度農村工作者約每小時 5 美元製作在地語言語音資料，轉售時另付權利金，至 2024 年已有逾 3 萬人參與（2024，https://news.microsoft.com/source/asia/features/village-by-village-creating-the-building-blocks-for-ai-tools-with-work-that-also-educates/）。")

add("2025","2025",SA,"Pakistan","24.86","67.01",
 "巴基斯坦撥 2,000 MW 電力給比特幣挖礦與 AI 資料中心 (Pakistan allocates 2,000 MW to bitcoin mining and AI data centres)","policy",
 "energy;surplus power;data centers;crypto mining;pakistan",
 "巴基斯坦財政部；巴基斯坦加密貨幣委員會（PCC）；Bilal bin Saqib",
 "2025 年 5 月 25 日巴基斯坦財政部宣布第一期撥出 2,000 MW 電力給比特幣挖礦與 AI 資料中心，把運轉率偏低電廠的閒置產能轉為收入；官方並以 Gharo-Keti Bandar 走廊 5 萬 MW 風能潛力招商。電力產能閒置的國家試圖把閒置電廠變成算力據點。",
 "",
 ["https://www.dawn.com/news/1913238",
  "https://www.arabnews.pk/pakistan/pakistan-allocates-2000mw-to-bitcoin-mining-ai-data-centers-in-digital-transformation-push-2602076"],
 "F1","巴基斯坦 2025 年把 2,000 MW 閒置發電產能撥給比特幣挖礦與 AI 資料中心，想把電力過剩轉為外匯收入（2025，https://www.dawn.com/news/1913238）。")

add("2024","2024",SA,"Bangladesh","23.81","90.41",
 "孟加拉斷網重創線上接案工作者 (Bangladesh internet blackout hits online freelancers)","disaster",
 "labor;online freelancing;internet shutdown;platform work;bangladesh",
 "孟加拉政府；孟加拉電子商務協會；孟加拉客服與外包協會（BACCO）；Fiverr、Freelancer 等平台上的接案者",
 "2024 年 7 月 18 日起學生抗議期間孟加拉斷網約五天，業者協會估計 7 月損失至少 3 億美元；接案者無法交件、失去客戶與平台排名。孟加拉在 2017 年牛津網路研究所研究中名列全球線上接案第二大供給國，這類平台數位勞動高度依賴網路，政治風險直接落在勞工身上。",
 "S6-T156",
 ["https://restofworld.org/2024/bangladesh-internet-blackout-tech-industry/"],
 "I4","孟加拉是全球第二大線上接案勞動供給國，2024 年斷網約五天造成業界估計至少 3 億美元損失，接案者失去客戶與平台排名（2024，https://restofworld.org/2024/bangladesh-internet-blackout-tech-industry/）。")

add("2024","2024",SA,"Sri Lanka","6.93","79.85",
 "斯里蘭卡《網路安全法》 (Sri Lanka Online Safety Act)","policy",
 "models;content regulation;platform liability;sri lanka",
 "斯里蘭卡國會；網路安全委員會；亞洲網際網路聯盟（AIC，成員含 Apple、Amazon、Google）；人權觀察",
 "2024 年 1 月 24 日斯里蘭卡國會以 108 比 62 通過法案，成立五人委員會認定「非法」內容並要求 Google、Facebook、X 等平台負責，違者最高五年徒刑；AIC 稱其為壓制異議的「嚴苛」制度並警告傷害外資。小國以內容管制要求外國平台負責，平台則以投資撤離施壓。",
 "",
 ["https://www.aljazeera.com/news/2024/1/24/sri-lanka-parliament-passes-bill-to-regulate-online-content"],
 "J6","斯里蘭卡 2024 年通過《網路安全法》，由五人委員會認定非法內容並要求外國平台負責，科技業聯盟以撤資風險反對（2024，https://www.aljazeera.com/news/2024/1/24/sri-lanka-parliament-passes-bill-to-regulate-online-content）。")

add("2025","2025",SA,"Nepal;United States","27.72","85.32",
 "尼泊爾封鎖 26 個未登記社群平台與 Z 世代抗議 (Nepal blocks 26 unregistered platforms, Gen Z protests)","movement",
 "consumer;platform registration;social media ban;protest;nepal",
 "尼泊爾通訊與資訊科技部；尼泊爾電信管理局；Facebook、YouTube、X 等平台；Z 世代抗議者",
 "2025 年 8 月 25 日尼泊爾要求外國社群平台七天內在當地登記，9 月初封鎖未登記的 26 個平台（含 Facebook、Instagram、YouTube、X），引發 Z 世代抗議，至少 19 人死亡，政府於 9 月 8 日撤銷禁令。小國要求外國平台在地化的能力有限，而年輕世代對平台的日常依賴使封鎖代價極高。",
 "",
 ["https://techcrunch.com/2025/09/08/nepal-reverses-social-media-ban-as-protests-turn-deadly"],
 "K1","尼泊爾 2025 年封鎖 26 個未在當地登記的外國平台，引發至少 19 人死亡的 Z 世代抗議後撤銷（2025，https://techcrunch.com/2025/09/08/nepal-reverses-social-media-ban-as-protests-turn-deadly）。")

add("2022","2025",SA,"India","28.61","77.21",
 "印度《電子廢棄物管理規則》2022 與 EPR 憑證市場 (India E-Waste (Management) Rules 2022)","policy",
 "waste;e-waste;extended producer responsibility;informal recycling;india",
 "印度環境森林與氣候變遷部；中央污染控制委員會（CPCB）；Daikin、Samsung、LG 等生產者；非正式回收業者",
 "規則於 2022 年 11 月 2 日公告、2023 年 4 月 1 日生效，要求生產者向登記回收商購買 EPR 憑證，回收目標由 2023-24 年 60% 升至 2027-28 年 80%。CPCB 統計 2024-25 財年電子廢棄物 140 萬噸（2017-18 為 70 萬噸），業者估計非正式部門仍處理約 75%；2025 年 4 月多家家電品牌在德里高等法院挑戰每公斤 22 盧比的憑證底價。",
 "S1-T086;S6-T215",
 ["https://www.iea.org/policies/25027-e-waste-management-rules-2022",
  "https://thedailybrief.zerodha.com/p/how-indias-e-waste-rules-found-their"],
 "M5","印度 2023 年起以 EPR 憑證要求生產者負擔回收，2024-25 財年電子廢棄物達 140 萬噸，業者估計非正式部門仍處理約 75%（2025，https://thedailybrief.zerodha.com/p/how-indias-e-waste-rules-found-their）。")

add("2025","2027",SA,"India","28.61","77.21",
 "印度《數位個人資料保護規則》2025 (Digital Personal Data Protection Rules, 2025)","policy",
 "governance;personal data;privacy;data protection;india",
 "印度電子資訊科技部（MeitY）；印度資料保護委員會",
 "2025 年 11 月 14 日印度公告 DPDP 規則，給予 18 個月分階段遵循期，並設資料保護委員會；未盡安全保障義務最高罰 250 億盧比（250 crore）。全球最大網路使用人口之一的個資使用規則確立，影響模型業者在印度蒐集與訓練使用者資料的條件。",
 "S6-T121",
 ["https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf"],
 "H5","印度 2025 年 11 月公告 DPDP 規則，給 18 個月遵循期，違反安全義務最高罰 250 crore 盧比，界定使用者資料在印度的使用條件（2025，https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf）。")

# ---------- Oceania & Pacific ----------
add("2025","2025",OC,"Australia;United States","-35.28","149.13",
 "美澳關鍵礦產與稀土供應架構 (US–Australia Framework for critical minerals and rare earths)","treaty",
 "governance;critical minerals;rare earths;gallium;australia;united states",
 "澳洲總理 Albanese；美國總統川普；Alcoa-Sojitz；Arafura",
 "2025 年 10 月在白宮簽署，兩國各出至少 10 億美元，支持未來六個月 85 億美元的優先計畫；澳洲對 Alcoa-Sojitz 在 Wagerup 的鎵回收計畫提供最多 2 億美元優惠股權（可供全球約 10% 鎵），並投資 Arafura Nolans 稀土計畫 1 億美元（可供全球約 5% 稀土）。澳洲從礦砂出口國轉向與美國綁定的「中國以外」加工供應。",
 "S6-T011",
 ["https://www.pm.gov.au/media/historic-critical-minerals-framework-signed-president-trump-and-prime-minister-albanese"],
 "M3","美澳 2025 年 10 月簽署關鍵礦產架構，各出至少 10 億美元支持 85 億美元計畫，包括可供全球約 10% 鎵的 Wagerup 回收計畫（2025，https://www.pm.gov.au/media/historic-critical-minerals-framework-signed-president-trump-and-prime-minister-albanese）。")

add("2022","2027",OC,"Australia","-29.82","115.27",
 "Iluka Eneabba 稀土精煉廠與政府貸款 (Iluka Eneabba rare earths refinery)","program",
 "materials;rare earths;refining;heavy rare earths;australia",
 "Iluka Resources；澳洲政府關鍵礦產融資機制（Export Finance Australia）；西澳州政府",
 "2022 年 4 月 Iluka 決定興建澳洲首座整合式稀土精煉廠，政府提供 12.5 億澳元無追索權貸款，設計年產 17,500 噸稀土氧化物（含鏑、鋱等重稀土）；成本升至 17–18 億澳元後，2024 年 12 月政府再加 4 億澳元，預計 2027 年試運轉。全球稀土生產高度集中，澳洲以國家貸款承擔大部分風險。",
 "S6-T011;S1-T111",
 ["https://wa.gov.au/government/announcements/australias-first-integrated-rare-earths-refinery",
  "https://announcements.asx.com.au/asxpdf/20241206/pdf/06cb7j6hn5gb5y.pdf"],
 "A2","澳洲政府以合計 16.5 億澳元貸款支持 Iluka 在 Eneabba 建整合式稀土精煉廠，年產 17,500 噸氧化物，預計 2027 年試運轉（2022–2024，https://announcements.asx.com.au/asxpdf/20241206/pdf/06cb7j6hn5gb5y.pdf）。")

add("2024","2024",OC,"Australia;United States;Canada","-33.87","151.21",
 "Blackstone 與 CPP 以 240 億澳元收購 AirTrunk (Blackstone and CPP Investments acquire AirTrunk)","other",
 "capital;private equity;data centers;australia;asia pacific",
 "Blackstone；CPP Investments；Macquarie Asset Management；PSP Investments；AirTrunk",
 "2024 年 9 月宣布，Blackstone 與加拿大退休基金 CPP 以逾 240 億澳元企業價值向 Macquarie 與 PSP 收購澳洲業者 AirTrunk，該公司在澳洲、日本、馬來西亞、香港、新加坡有逾 800 MW 已承諾容量；為 Blackstone 在亞太最大投資。澳洲資料中心成為北美私募與退休基金的另類資產。",
 "S6-T063",
 ["https://www.financierworldwide.com/blackstone-acquires-airtrunk-in-a24bn-transaction"],
 "G1","澳洲資料中心業者 AirTrunk 2024 年以逾 240 億澳元賣給 Blackstone 與 CPP，在五個亞太市場有逾 800 MW 容量，為 Blackstone 亞太最大投資（2024，https://www.financierworldwide.com/blackstone-acquires-airtrunk-in-a24bn-transaction）。")

add("2026","2036",OC,"Australia","-33.87","151.21",
 "AEMO 預測資料中心用電十年增七倍 (AEMO forecasts sevenfold rise in data centre electricity use)","publication",
 "energy;electricity demand;data centers;grid;australia",
 "澳洲能源市場營運機構（AEMO）",
 "AEMO 2026 年 8 月《電力供應機會說明》估計國家電力市場內約 165 座資料中心年用電約 5 TWh（約占 3%），2035-36 年將升至約 34 TWh（約 13%），高成長情境達 52 TWh；但 2025 年清單中 36% 的計畫已取消，成長集中在新南威爾斯與維多利亞。",
 "",
 ["https://w.media/aemo-australias-data-centres-to-use-34twh-by-2035-36/",
  "https://www.itnews.com.au/news/aemo-predicts-seven-fold-rise-in-data-centre-power-use-over-next-decade-628396"],
 "F1","AEMO 2026 年預測澳洲資料中心用電由約 5 TWh（約 3%）增至 2035-36 年約 34 TWh（約 13%），集中在新南威爾斯與維多利亞（2026，https://w.media/aemo-australias-data-centres-to-use-34twh-by-2035-36/）。")

add("2023","2026",OC,"Federated States of Micronesia;Kiribati;Nauru;Australia;Japan;United States","1.33","172.98",
 "東密克羅尼西亞海底電纜 (East Micronesia Cable System)","program",
 "hardware;submarine cables;geopolitics;pacific;connectivity",
 "FSM Telecommunications Cable Corporation；BwebweriKi Net Limited；Nauru Fibre Cable Corporation；NEC；澳洲（AIFFP）、日本、美國政府",
 "2023 年 6 月 NEC 獲約 2,250 公里電纜合約，連接吉里巴斯塔拉瓦、諾魯、密克羅尼西亞 Kosrae 與 Pohnpei，由澳、日、美三國贈款支持；2026 年 5 月完工移交。太平洋島國的國際頻寬由澳日美以贈款支持、日本廠商承建。",
 "S3-T150;S3-T157;S3-T020",
 ["https://lightwaveonline.com/network-design/high-speed-networks/article/14294814/nec-named-supply-and-installation-contractor-for-the-east-micronesia-cable-system",
  "https://www.submarinenetworks.com/en/systems/trans-pacific/emcs/nec-completes-construction-of-emcs"],
 "D4","東密克羅尼西亞電纜長約 2,250 公里，由澳、日、美贈款、NEC 承建，2026 年完工，連接吉里巴斯、諾魯與密克羅尼西亞（2026，https://www.submarinenetworks.com/en/systems/trans-pacific/emcs/nec-completes-construction-of-emcs）。")

add("2025","2025",OC,"Australia","-35.28","149.13",
 "澳洲排除 AI 訓練的文字與資料探勘例外 (Australia rules out text and data mining exception for AI)","policy",
 "data;copyright;text and data mining;licensing;australia",
 "澳洲司法部長 Michelle Rowland；生產力委員會；Tech Council of Australia；APRA AMCOS；News Corp Australia",
 "2025 年 10 月 27 日澳洲司法部長宣布不會為 AI 訓練設文字與資料探勘例外，回應生產力委員會期中報告與 OpenAI、Google 的要求；改由著作權與 AI 參考小組研議授權機制。創作者團體與新聞業歡迎，訓練資料在澳洲須走授權路線。",
 "",
 ["https://www.itnews.com.au/news/government-rules-out-ai-training-exemption-in-copyright-laws-621309"],
 "H10","澳洲 2025 年 10 月排除 AI 訓練的文字與資料探勘例外，訓練資料改走授權路線（2025，https://www.itnews.com.au/news/government-rules-out-ai-training-exemption-in-copyright-laws-621309）。")

add("2022","2023",OC,"New Zealand;United States","-35.00","173.26",
 "Te Hiku Media 毛利語語音資料與 Whisper 爭議 (Te Hiku Media, te reo Māori speech data and Whisper)","movement",
 "data;indigenous data sovereignty;local languages;speech data;new zealand",
 "Te Hiku Media；Peter-Lucas Jones；OpenAI",
 "Te Hiku Media 以群眾募集錄音建立毛利語語音辨識，十天收集逾 300 小時錄音，並以 Kaitiakitanga 授權規定資料不得用於監控或歧視；2022 年 9 月 OpenAI 推出的 Whisper 訓練資料含 1,381 小時毛利語（總計 68 萬小時網路音訊），Te Hiku 表示憂慮，並已拒絕企業商業化其資料的提議。",
 "S3-T204",
 ["https://www.itu.int/hub/2022/08/ai-indigenous-languages-maori-te-reo/",
  "https://www.rnz.co.nz/news/national/487275/indigenous-groups-in-nz-us-fear-colonisation-as-ai-learns-languages"],
 "H7","毛利社群媒體 Te Hiku Media 以 Kaitiakitanga 授權自管毛利語語音資料，而 OpenAI Whisper 的訓練資料含 1,381 小時毛利語（2023，https://www.rnz.co.nz/news/national/487275/indigenous-groups-in-nz-us-fear-colonisation-as-ai-learns-languages）。")

add("2024","2024",OC,"New Zealand;United States","-36.80","174.74",
 "Microsoft 紐西蘭首座超大規模雲端區域啟用 (Microsoft opens New Zealand's first hyperscale cloud region)","program",
 "datacenter;cloud region;geothermal;new zealand",
 "Microsoft；Contact Energy；Fonterra；ASB Bank",
 "2024 年 12 月 Microsoft 在奧克蘭北岸啟用紐西蘭首座超大規模雲端區域，以 10 年合約向 Contact Energy 購買 Te Huka 3 地熱電廠（51.4 MW）的電力，並採無水氣冷；Microsoft 2022 年為該地熱廠開發支付 3 億元。紐西蘭以再生能源電網吸引雲端在地化。",
 "",
 ["https://news.microsoft.com/source/asia/2024/12/11/new-zealands-first-hyperscale-cloud-is-open-for-business/",
  "https://www.rnz.co.nz/news/top/536389/microsoft-opens-first-hyperscale-data-centre-in-new-zealand"],
 "E4","Microsoft 2024 年在奧克蘭啟用紐西蘭首座超大規模雲端區域，以 10 年地熱購電合約（Te Huka 3，51.4 MW）供電（2024，https://news.microsoft.com/source/asia/2024/12/11/new-zealands-first-hyperscale-cloud-is-open-for-business/）。")

with open(OUT + r"\r1_timeline.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=F)
    w.writeheader()
    with open(OUT + r"\r1_overview_add.jsonl", "w", encoding="utf-8") as g:
        for i, r in enumerate(rows, 1):
            rid = f"R1-{i:02d}"
            w.writerow({"id": rid, **{k: r[k] for k in F[1:]}})
            g.write(json.dumps({"id": rid, "code": r["_code"], "text": r["_ov"]}, ensure_ascii=False) + "\n")
print(len(rows))
