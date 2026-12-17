# 第 2 組：D 伺服器網路物流／E 資料中心／F 能源與水／G 資本

（資料查核日期：2026-12-17。數字皆附資料年份與出處；不同估計並列。）

## D 層　伺服器、網路與物流

### D1 伺服器組裝

把 GPU、CPU、記憶體、主機板、電源、散熱組成整櫃 AI 伺服器（如 Nvidia GB200 NVL72），屬代工（ODM／EMS）產業。主要廠商是台灣的鴻海、廣達、緯創（緯穎）、英業達，以及美國的美超微。鴻海自估 2024 年 AI 伺服器全球市佔 40%，2023 年為 30%（https://www.malaymail.com/news/money/2024/05/31/foxconn-eyes-40pc-global-ai-server-market-share/137408）。DigiTimes 估台灣占全球 AI 伺服器約 90%；經濟部則稱台灣生產全球 83% 的伺服器，兩者口徑不同（https://www.yahoo.com/tech/taiwan-produces-90-worlds-ai-150859911.html）。TrendForce 估 2024 年 AI 伺服器出貨約 165.5 萬台（https://iconnect007.com/article/139823/global-server-shipments-expected-to-increase-by-205-in-2024-with-ai-servers-accounting-for-around-121/139820/design）。組裝地點從中國移往台灣、越南、泰國（廣達 2024 年擴建泰國廠，https://www.trendforce.com/news/2024/11/05/news-taiwanese-ai-supply-chain-expands-in-southeast-asia-amid-investments-from-csps/），再往墨西哥（鴻海瓜達拉哈拉，約 9 億美元）和美國德州（Nvidia 2025 年宣布，https://blogs.nvidia.com/blog/nvidia-manufacture-american-made-ai-supercomputers-us/）。組裝毛利薄，價值集中在晶片設計與晶圓代工；組裝國主要拿到就業，同時承擔關稅與地緣風險。

### D2 零組件（PCB、電源、散熱）

AI 伺服器需要高層數 PCB、高功率電源和液冷系統。PCB 方面，泰國 BOI 統計 2022 年到 2025 年中有逾 180 件 PCB 投資案，總額逾 2,000 億泰銖，申請者多為中國與台灣廠商，例如欣興、臻鼎、深南、勝宏（https://www.nationthailand.com/business/tech/40054942）。電源方面，台達與光寶是要角：台達泰國 2025 年 AI 相關產品占營收 42%（https://www.japantimes.co.jp/business/2025/08/14/tech/thailand-delta-ai-boom）。散熱方面有台灣的奇鋐、雙鴻和美國的 Vertiv。Vertiv 2024 年與 Nvidia 推出單櫃 132kW 的參考設計（https://investors.vertiv.com/news/news-details/2024/Vertiv-Codevelops-with-NVIDIA-Complete-Power-and-Cooling-Blueprint-for-NVIDIA-GB200-NVL72-Platform/default.aspx）。單櫃功率大增，散熱與電源廠商的地位因此提升。PCB 製程用水量大、廢水多，這些負擔隨產能轉移到泰國。奇鋐、雙鴻的市佔數字未查到公開來源（見 notes）。

### D3 網通與光通訊

GPU 之間要靠交換器與光模組高速互連。800G 以上光模組的主要供應商是中國的中際旭創、新易盛，以及美國的 Coherent、Lumentum。市佔估計差異很大：產業部落格稱中際旭創占 Nvidia 光模組採購過半；另一中文報導稱「龍頭中國廠」占 800G–1.6T 全球 23.4%（https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint）。這兩個數字都待查證。TrendForce 估 800G 以上出貨從 2025 年 2,400 萬個增至 2026 年約 6,300 萬個。中際旭創為避開美中管制風險，在泰國設廠供應北美。下一步是矽光子與共同封裝光學（CPO）：Nvidia 2025 年發表的交換器由台積電封裝（https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories），價值可能從模組廠移向晶圓代工與封裝。

### D4 海底電纜與骨幹網路

約 95% 的洲際網路流量走海纜（99% Invisible，2026，https://99percentinvisible.org/episode/672-transatlantic-fiber-optic-expialidocious/）。1988 年 TAT-8 開啟光纖海纜時代。製造與鋪設由少數廠商寡占：美國 SubCom、日本 NEC、法國 ASN，以及中國 HMN（前身為華為海洋，2020 年轉給亨通，https://www.datacenterdynamics.com/en/news/amid-sanctions-huawei-plans-sell-its-submarine-cable-business-hengtong/）。過去由電信聯盟出資，現在 Google、Meta、Microsoft、Amazon 控制約一半頻寬，並自建纜線，例如 2Africa（2020，37,000 公里，23 國）和 Waterworth（2025，50,000 公里，https://engineering.fb.com/2025/02/14/connectivity/project-waterworth-ai-subsea-infrastructure/）。海纜也是地緣戰場：美方施壓讓 SEA-ME-WE 6 改由 SubCom 承建（https://www.lightreading.com/cable-technology/us-hardball-drove-chinese-vendor-from-huge-cable-project-reports）；2024 年紅海斷纜影響當地約 25% 流量（https://ttnews.com/articles/anchor-severed-cables）。沿線國家獲得頻寬，但路由與所有權集中在美國平台企業手上。

### D5 物流與灰色市場

美國 2022 年起限制先進 GPU 出口中國，管制晶片因此經第三地轉運，新加坡、馬來西亞、泰國都在路線上。新加坡 2025 年起訴三人，指其騙購 Dell、美超微伺服器並轉運馬來西亞，交易額約 3.9 億美元（https://www.scmp.com/news/asia/southeast-asia/article/3300526/3-men-singapore-charged-over-nvidia-server-fraud-linked-china）。美國司法部 2025 年 12 月的「守門人行動」查扣逾 5,000 萬美元 GPU，並指該網絡涉及至少 1.6 億美元的晶片（https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network）。馬來西亞 2025 年 7 月起，對美國原產 AI 晶片的出口、轉運與過境實施許可制（https://www.miti.gov.my/miti/resources/Media%20Release/[FINAL]%5FMITI%5FPress%5FStmt%5FMalaysia%5FRegulates%5FTrade%5Fof%5FUS%5FAI%5FChips%5F2025-07-14.pdf）。灰色市場的利潤落在中間商；執法成本與外交壓力則落在轉運國。走私總量沒有可靠的公開估計。

## E 層　資料中心

### E1 開發與營運

資料中心產業分兩類：一類是託管與批發業者，如 Equinix、Digital Realty、AirTrunk、GDS；另一類是雲端業者自建。北維吉尼亞的起點是 1992 年的 MAE-East 交換點，今天規模比其後五大市場加總還大（https://www.loudoun.gov/6408/Data-Centers-The-Loudoun-Story）。新聚落沿電力、土地、海纜和政策分布：
- 柔佛：DC Byte 估 2024 年容量逾 1,500MW；Knight Frank 估 2026 年運轉中 1,110MW（https://fortune.com/asia/2025/04/17/malaysia-ai-data-centers-johor/；https://techrepublic.com/article/news-data-center-johor-apac-malaysia/）。
- 墨西哥克雷塔羅：2022 年以來約 120 億美元。
- 西班牙亞拉岡：AWS 2024 年宣布 157 億歐元（https://aboutamazon.eu/news/job-creation-and-investment/aws-plans-to-invest-15-7-billion-in-spain-supporting-the-creation-of-17-500-jobs-annually-in-local-businesses）。
- 印度維沙卡帕特南：Google 2025 年宣布 150 億美元。
- 肯亞奧卡里亞：微軟與 G42 2024 年宣布 10 億美元的地熱資料中心（https://news.microsoft.com/2024/05/22/microsoft-and-g42-announce-1-billion-comprehensive-digital-ecosystem-initiative-for-kenya/）。

地方政府常以稅收換取投資，但資料中心直接創造的就業不多。

### E2 營建與設備

資料中心是大型電力工程，需要變壓器、開關設備、不斷電系統和柴油備用發電機。Wood Mackenzie 估 2025 年美國電力變壓器短缺 30%、配電變壓器短缺 10%；2025 年第二季電力變壓器交期平均 128 週（https://www.woodmac.com/news/opinion/mind-the-gap-tackling-supply-chain-challenges-in-the-electric-td-sector/）。2026 年另有報導稱大型變壓器交期超過三年，各報導口徑不同。主要供應商名單與市佔本組未查到公開來源（見 notes）。柴油發電機的負擔留在當地：2024 年維吉尼亞有 177 張資料中心空污許可，勞登郡占 85 張（https://virginiamercury.com/2024/11/13/virginia-environmental-regulators-make-info-on-data-center-operations-more-publicly-accessible/）；全州備用發電機逾 13,500 台（https://technical.ly/entrepreneurship/mapped-virginia-data-centers-thousands-of-backup-generators/）。電網業者與資料中心搶同一批設備，成本最後可能轉嫁到一般電價。

### E3 選址與在地爭議

選址看電力、土地、水、稅收優惠和網路，常落在郊區或農村，近年社區抗爭增加。
- 曼非斯：xAI 的 Colossus 2025 年被指未經許可運轉至少 35 具燃氣渦輪，2026 年 NAACP 就 Southaven 廠提告（https://techcrunch.com/2025/06/18/xai-is-facing-a-lawsuit-for-operating-over-400-mw-of-gas-turbines-without-permits；https://earthjustice.org/case/xai-illegal-gas-power-plant-data-center-colossus）。空污落在黑人社區。
- 維吉尼亞：2,100 英畝的 Prince William Digital Gateway 重劃 2025 年被判無效（https://wtop.com/prince-william-county/2025/08/judge-voids-digital-gateway-rezoning-in-prince-william-county/）。
- 亞利桑那：土桑市議會 2025 年以 7 比 0 否決 Project Blue（https://azluminaria.org/2025/08/06/tucson-city-council-rejects-project-blue-amid-intense-community-pressure/）。
- 柔佛：Gelang Patah 居民 2026 年抗議施工揚塵與用水（https://kontinentalist.com/stories/data-centres-in-johor-singapore-batam）。

衝突點包括稅收、噪音、空污、用水和電價：利益多歸企業與州政府，負擔多落在鄰近社區。

### E4 國家級布局

不少國家把算力當成基礎建設來規劃：
- 中國「東數西算」：2022 年 2 月正式啟動「8 大樞紐、10 大集群」，把不需低延遲的運算移往內蒙古、寧夏、甘肅、貴州等電價低的西部（https://en.people.cn/n3/2022/0220/c90000-9960400.html）。
- 阿聯：2025 年宣布 5GW 美阿 AI 園區，其中 1GW 是 Stargate UAE，首期 200MW 預計 2026 年上線（https://www.mediaoffice.abudhabi/en/technology/global-tech-alliance-launches-stargate-uae/）。
- 沙烏地：Humain 目標 2030 年 1.9GW。
- 北歐：延續 2011 年 Facebook 呂勒奧機房（S3-T141）的路線。Stargate Norway 在北極圈內的納爾維克，初期 230MW，以水力供電（https://openai.com/index/introducing-stargate-norway）。

國家級計畫以電力、土地和資本換取「主權 AI」與產業地位。海灣國家的計畫還綁定美國晶片許可與對美投資（見 G4）。

## F 層　能源與水

### F1 電力與電網（含用電總量估計）

用電總量有兩組主要估計，口徑不同，宜並列：
- IEA《Energy and AI》（2025）：2024 年全球資料中心用電約 415TWh（占全球 1.5%），2030 年基準情境約 945TWh；2024 年美國占 45%、中國 25%、歐洲 15%（https://www.iea.org/reports/energy-and-ai/executive-summary）。
- LBNL（2024）：美國 2023 年 176TWh（占全國 4.4%），2028 年估 325–580TWh（6.7%–12%）（https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report）。

小型電網先碰到上限。愛爾蘭資料中心用電占全國比例從 2015 年 5% 升到 2024 年 22%，2021 年起都柏林實質暫停新接電；2025 年 12 月新規要求新資料中心自備發電，且 80% 用電來自新增的再生能源（https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/）。新加坡 2019 年暫停新資料中心，2023 年只分配約 80MW（https://www.edb.gov.sg/en/news-and-insights/four-data-centre-proposals-selected-as-part-of-pilot-data-centre-call-for-application）。美國則回頭蓋天然氣電廠，例如路易斯安那為 Meta 新建約 2.3GW 燃氣電廠（https://lailluminator.com/2025/08/20/entergy-meta/）。長期電價風險可能轉給一般用戶。

### F2 核能

雲端業者想要全天候的低碳電力，因此轉向核能：
- Microsoft：2024 年與 Constellation 簽 20 年購電協議，重啟三哩島一號機（約 835MW），預計 2028 年上線，資本支出約 16 億美元（https://www.constellationenergy.com/news/2024/Constellation-to-Launch-Crane-Clean-Energy-Center-Restoring-Jobs-and-Carbon-Free-Power-to-The-Grid.html）。
- Google：向 Kairos 採購最多 500MW 小型模組化反應爐（SMR），首座目標 2030 年（https://blog.google/outreach-initiatives/sustainability/google-kairos-power-nuclear-energy-agreement/）。
- Amazon：領投 X-energy 5 億美元，目標 2039 年前上線 5GW（https://aboutamazon.com/news/sustainability/amazon-smr-nuclear-energy）。

目前還沒有商轉的 SMR，時程被評為樂觀（TechCrunch，2024）。核能復興的利益落在美國核電業者與新創；核廢料、審查成本和延誤風險則由公共部門與地方承擔。這類交易目前集中在美國。

### F3 再生能源與碳排

雲端業者是全球最大的企業再生能源購電協議（PPA）買家之一，但 AI 擴張讓排放上升：
- Google：2023 年排放 1,430 萬噸 CO2e，比 2019 年高 48%（https://www.theregister.com/2024/07/02/google_datacenter_emissions/）。
- Microsoft：FY2023 總排放比 2020 年高 29.1%，主要來自建資料中心帶來的範疇 3（鋼材、水泥、晶片）（https://blogs.microsoft.com/on-the-issues/2024/05/15/microsoft-environmental-sustainability-report-2024/）。

IEA 估到 2035 年，資料中心新增用電約一半由再生能源供應，天然氣增加約 175TWh，主要在美國。年度「100% 再生能源匹配」與每小時實際用電的差距、供應鏈的隱含碳，是會計上的爭議點。企業 PPA 的實際規模未查到 2024–2025 年的公開統計（見 notes）。碳排的外部成本由全球分擔，綠電資源則集中流向大企業。

### F4 用水

資料中心用水分兩類：直接用水（蒸發冷卻）和間接用水（發電）。爭議集中在乾旱地區：
- 智利 Cerrillos：Google 原揭露每日約 760 萬公升；2024 年 2 月環境法院部分撤銷許可，9 月 Google 暫停原計畫（https://datacenterdynamics.com/en/news/chile-partially-reverses-google-data-center-permit-over-water-use-concerns）。
- 烏拉圭：2023 年遇約 74 年來最嚴重乾旱，Google 計畫被迫改採氣冷（https://www.context.news/big-tech/in-latin-america-data-center-plans-fuel-water-worries）。
- 墨西哥克雷塔羅：微軟取得每年 2,500 萬公升地下水權，相當科隆市公共與都市用水配額的 24%（https://www.context.news/ai/thirsty-data-centres-spring-up-in-water-poor-mexican-town）。
- 西班牙塔拉韋拉：Meta 未公開確切用水量，估計值不一（https://www.iagua.es/noticias/redaccion-iagua/meta-ultima-en-talavera-un-centro-de-datos-de-1-000-me-que-se-abastecera-de-agua-del-tajo-por-la-red-municipal）。
- 亞利桑那：土桑否決案主因也是用水。

共同問題是業者不公開用水量。改用氣冷會增加用電，水的負擔就轉成電的負擔。

## G 層　資本

### G1 雲端業者資本支出

AI 基礎建設主要靠四大雲端業者（Microsoft、Alphabet、Amazon、Meta）的資本支出推動。微軟 2025 年 1 月宣布 2025 財年將投入約 800 億美元建 AI 資料中心，過半在美國；2024 財年資本支出為 557 億美元（https://www.nbcnews.com/business/business-news/microsoft-expects-spend-80-billion-ai-enabled-data-centers-12-months-rcna186176）。四家合計的估計如下：
- 2024 年：約 2,000 億美元（Bloomberg，https://www.bloomberg.com/news/articles/2024-11-01/tech-giants-are-set-to-spend-200-billion-this-year-chasing-ai）。
- 2025 年：逾 4,000 億美元（eMarketer，https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout）。
- 2026 年：約 6,500 億美元（Bloomberg，2026 年 2 月）。

各家財年與口徑不同，數字只能看量級。這些支出向下流到 Nvidia、台積電、台灣 ODM、電力設備與營建業。資本與決策集中在少數美國企業，各國地方政府則競相提供優惠，爭取設廠。

### G2 主權基金與海灣資本

海灣國家把石油收入轉投 AI：
- 阿布達比：2024 年 3 月成立 MGX，穆巴達拉與 G42 為創始夥伴，目標數年內資產逾 1,000 億美元（https://www.thenationalnews.com/business/technology/2024/03/11/abu-dhabi-sets-up-technology-investment-company-mgx-amid-ai-push）。MGX 是 2025 年 1 月 Stargate 的股權出資者之一。Stargate 計畫四年投入 5,000 億美元，首期 1,000 億，由軟銀主導財務（https://openai.com/index/announcing-the-stargate-project/）。
- 沙烏地：PIF 2025 年 5 月成立 Humain，首期採購 1.8 萬顆 GB300，AMD 承諾 100 億美元合作（https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia）。

日本（軟銀）與海灣資本流入美國 AI 基礎建設，換取晶片、技術與在地算力園區。資金方得到地緣位置與產業轉型的機會，但也被捲入美中選邊（見 G4）。

### G3 新興 GPU 雲與融資

新興 GPU 雲（neocloud，如 CoreWeave；Crusoe 則承建 Stargate 阿比林園區）向 Nvidia 買卡、租給 AI 公司，資金大量來自私募信貸：
- CoreWeave 2024 年 5 月取得 Blackstone 領頭的 75 億美元債務融資（https://www.blackstone.com/news/press/coreweave-secures-7-5-billion-debt-financing-facility-led-by-blackstone-and-magnetar/）。前一筆債務以 GPU 作擔保。
- CoreWeave 2025 年 3 月上市，募資 15 億美元。招股書顯示微軟占 2024 年營收 62%，年底負債約 80 億美元（https://www.axios.com/2025/03/28/coreweave-ipo）。

雲端業者也把資料中心移到資產負債表外：2025 年 10 月 Meta 與 Blue Owl 合資，發行約 273 億美元債券興建 Hyperion，被稱為史上最大私募債（https://fortune.com/2025/10/31/metas-27-billion-bet-turns-ai-compute-into-wall-streets-hottest-new-investment/）。這讓建設速度加快，但若 GPU 貶值或租約不續，風險會轉給債券與信貸投資人。

### G4 投資審查

資本流動也成了科技管制的一環：
- 美國財政部「對外投資審查」2025 年 1 月 2 日生效，禁止或要求申報美國人對中、港、澳的 AI、半導體、量子投資（https://www.clearygottlieb.com/news-and-insights/publication-listing/long-awaited-us-outbound-investment-regime-published-will-become-effective-january-2-2025）。
- 反向的外資審查由 CFIUS 負責。參院銀行委員會少數黨報告（黨派觀點）稱 CFIUS 2025 年 3 月核准 G42 投資 Cerebras（https://www.banking.senate.gov/imo/media/doc/americannationalsecurityforsalebhuaminoritystaffreport.pdf）。
- 阿聯 G42：2024 年 4 月微軟以 15 億美元入股，交易附對美阿政府的安全保證；據報 G42 移除華為設備，並已出脫中國持股（https://www.geekwire.com/2024/microsoft-invests-1-5b-in-g42-the-emirati-ai-holding-company-based-in-abu-dhabi/）。
- 晶片許可：美國商務部 2025 年 11 月准 G42 與 Humain 各購相當 3.5 萬顆 GB300，阿聯承諾對美等額投資（https://commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports）。

投資審查、晶片許可和對美投資承諾綁在一起；中國資本則被排除在這個圈子之外。
