import csv, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "g2_timeline.csv")
H = ["id","year_start","year_end","region","country","lat","lon","name","type","issue","actors","outcome","linked_ids","sources"]
R = []
def e(ys, ye, region, country, lat, lon, name, typ, issue, actors, outcome, linked, sources):
    R.append([None, ys, ye, region, country, f"{lat:.2f}", f"{lon:.2f}", name, typ, issue, actors, outcome, linked, " ; ".join(sources)])

# ---------- D1 伺服器組裝 ----------
e(2024,2026,"Latin America & Caribbean","Mexico; Taiwan",20.67,-103.35,
  "鴻海墨西哥瓜達拉哈拉 GB200 伺服器廠 (Foxconn GB200 superchip plant in Guadalajara)","program",
  "hardware;ai servers;nearshoring;mexico;foxconn",
  "鴻海；Nvidia；哈利斯科州政府；OpenAI（Stargate）",
  "鴻海 2024 年宣布在哈利斯科州興建號稱全球最大的 GB200 伺服器廠，州長稱投資約 9 億美元；2025 年 Nvidia 拉美主管表示 GB200 NVL72 已在墨西哥量產、主要供應 Stargate。伺服器組裝從中國、台灣向北美近岸移動，墨西哥拿到組裝就業，核心晶片與利潤仍在美台。",
  "",["https://sg.finance.yahoo.com/news/foxconn-says-building-worlds-largest-024924787.html",
      "https://expansion.mx/tecnologia/2025/04/07/foxconn-ya-hace-data-centers-de-nvidia-en-mexico",
      "https://mexiconewsdaily.com/business/foxconn-nvidia-mexico-superchip-plant"])
e(2025,2026,"North America","United States; Taiwan",29.76,-95.37,
  "Nvidia 在德州製造 AI 超級電腦（鴻海休士頓、緯創沃斯堡）(Nvidia AI supercomputer manufacturing in Texas)","program",
  "hardware;ai servers;reshoring;tariffs;united states",
  "Nvidia；鴻海；緯創；台積電",
  "2025 年 4 月 Nvidia 宣布與鴻海（休士頓）、緯創（達拉斯–沃斯堡地區）在德州建超級電腦組裝廠，目標四年內在美生產最多 5,000 億美元 AI 基礎設施；緯創後來在沃斯堡啟用 32.4 萬平方英尺工廠。關稅壓力把台灣 ODM 的最後組裝環節拉進美國。",
  "S3-T155",["https://blogs.nvidia.com/blog/nvidia-manufacture-american-made-ai-supercomputers-us/",
             "https://www.theregister.com/2025/04/15/nvidia_made_in_america/",
             "https://blogs.nvidia.com/blog/nvidia-and-partners-build-in-america-for-america/"])
e(2023,2024,"East Asia","Taiwan",25.03,121.56,
  "台灣代工廠主導 AI 伺服器組裝 (Taiwanese ODMs dominate AI server assembly)","other",
  "hardware;ai servers;odm;taiwan;market share",
  "鴻海；廣達；緯創；英業達；美超微",
  "鴻海 2024 年自估 AI 伺服器全球市佔將由 30%（2023）升到 40%；DigiTimes 估台灣占全球 AI 伺服器約 90%，經濟部稱台灣生產全球 83% 伺服器（口徑不同）。TrendForce 估 2024 年 AI 伺服器出貨約 165.5 萬台。能做 Nvidia 整櫃伺服器的只有少數廠商，組裝高度集中在台灣企業。",
  "",["https://www.malaymail.com/news/money/2024/05/31/foxconn-eyes-40pc-global-ai-server-market-share/137408",
      "https://www.yahoo.com/tech/taiwan-produces-90-worlds-ai-150859911.html",
      "https://iconnect007.com/article/139823/global-server-shipments-expected-to-increase-by-205-in-2024-with-ai-servers-accounting-for-around-121/139820/design"])
e(2024,2024,"Southeast Asia","Thailand; Vietnam; Taiwan",13.75,100.50,
  "台灣伺服器廠擴產東南亞（廣達泰國、鴻海越南）(Taiwanese server makers expand in Southeast Asia)","other",
  "hardware;ai servers;china plus one;thailand;vietnam",
  "廣達；鴻海（工業富聯）；緯穎；英業達",
  "2024 年 8 月廣達宣布投資 8.5 億泰銖（約 2,500 萬美元）擴建泰國伺服器廠；鴻海以越南與台灣為兩大伺服器生產基地。雲端業者要求「中國以外」產能，東南亞承接組裝與就業。",
  "",["https://www.trendforce.com/news/2024/11/05/news-taiwanese-ai-supply-chain-expands-in-southeast-asia-amid-investments-from-csps/"])
e(2023,2024,"Southeast Asia","Malaysia; United States",1.49,103.74,
  "美超微馬來西亞柔佛廠 (Supermicro Malaysia manufacturing campus)","program",
  "hardware;ai servers;liquid cooling;malaysia;johor",
  "美超微（Supermicro）；YTL 集團；緯穎",
  "美超微 2023 年稱在美、台、荷、馬的整合廠可月產 5,000 櫃，並在馬來西亞興建多棟廠房；2024 年底傳出因公司財務風波延後，美超微則稱年底投產，兩方說法不一（待查證）。",
  "",["https://www.supermicro.com/en/pressreleases/supermicro-expands-global-manufacturing-footprint-increasing-worldwide-rack-scale",
      "https://www.theregister.com/2024/06/19/supermicro_liquid_cooled_facilities/",
      "https://www.trendforce.com/news/2024/11/13/news-supermicro-reaffirms-unchanged-expansion-plans-for-malaysia-plant-cites-strong-order-demand/"])

# ---------- D2 零組件 ----------
e(2022,2026,"Southeast Asia","Thailand; China; Taiwan",14.05,101.37,
  "泰國印刷電路板投資潮 (Thailand PCB investment boom)","program",
  "hardware;pcb;ai servers;thailand;boi incentives",
  "泰國投資促進委員會（BOI）；欣興；臻鼎；深南電路；勝宏科技；華通",
  "BOI 資料：2022 年至 2025 年中超過 180 件 PCB 投資案申請獎勵、總額逾 2,000 億泰銖，申請者多為中國與台灣企業，近 60 家在泰國設新廠；業者承認 AI 需求是主因。PCB 產能從中國、台灣外移，泰國承接用地、用水與廢水處理的負擔。",
  "",["https://www.nationthailand.com/business/tech/40054942",
      "https://www.thailand.go.th/issue-focus-detail/boi-approves-thb65bn-expansion-by-worlds-top-pcb-maker-strengthening-thailands-high-tech-manufacturing-base?hl=en",
      "https://www.nationthailand.com/business/investment/40056642"])
e(2024,2025,"Southeast Asia","Thailand; Taiwan",13.60,100.70,
  "台達泰國轉向 AI 資料中心電源與液冷 (Delta Electronics Thailand pivots to AI data-center power)","program",
  "hardware;power supply;liquid cooling;thailand;delta",
  "台達電子；台達泰國；Macquarie",
  "台達泰國 2024 年規劃在泰新建四座廠支援 EV 與 AI；管理層預期 AI 資料中心營收占比由個位數升到兩位數，2025 年報導稱 AI 相關產品已占 42%、年底可望達一半。電源與散熱是 GPU 機櫃中台灣廠商的另一個強項。",
  "",["https://www.nationthailand.com/business/40069801",
      "https://www.japantimes.co.jp/business/2025/08/14/tech/thailand-delta-ai-boom",
      "https://www.deltathailand.com/en/corporate-detail/15/272/Delta-Future-Industry-Summit-2024"])
e(2024,2024,"North America","United States",39.96,-82.99,
  "Vertiv 與 Nvidia 推出 GB200 NVL72 電力與液冷參考設計 (Vertiv–Nvidia GB200 NVL72 power and cooling blueprint)","technology",
  "hardware;liquid cooling;power;rack density;vertiv",
  "Vertiv；Nvidia",
  "2024 年 10 月 Vertiv 發布與 Nvidia 共同開發的 7MW 參考設計，單櫃功率最高 132kW，結合液冷與氣冷。單櫃功率從傳統約 10kW 跳到上百 kW，散熱從選配變成必需，帶動冷卻與電力設備廠的市場。（數字為廠商說法）",
  "",["https://investors.vertiv.com/news/news-details/2024/Vertiv-Codevelops-with-NVIDIA-Complete-Power-and-Cooling-Blueprint-for-NVIDIA-GB200-NVL72-Platform/default.aspx",
      "https://www.nasdaq.com/press-release/vertiv-codevelops-nvidia-complete-power-and-cooling-blueprint-nvidia-gb200-nvl72"])

# ---------- D3 網通與光通訊 ----------
e(2023,2026,"East Asia","China; Thailand; United States",31.30,120.62,
  "中際旭創 800G 光模組與泰國設廠 (Innolight 800G optical transceivers and Thailand plant)","other",
  "hardware;optical transceivers;china;thailand;export controls",
  "中際旭創（Innolight）；新易盛；Nvidia；Google",
  "中國廠商在 AI 用 800G 以上光模組占重要地位，但市佔估計差異大：產業部落格稱中際旭創占 Nvidia 光模組採購過半，另一中文報導稱龍頭中國廠占 800G–1.6T 全球 23.4%；TrendForce 估 800G 以上出貨由 2025 年 2,400 萬升至 2026 年約 6,300 萬。為避開美中管制風險，旭創在泰國設廠供應北美（市佔數字待查證）。",
  "",["https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint",
      "https://newsletter.semianalysis.com/p/nvidias-optical-ascent-1b-revenue",
      "https://www.bangkokbiznews.com/economics/1244438"])
e(2025,2026,"North America","United States; Taiwan",37.34,-121.89,
  "Nvidia 發表共同封裝光學（矽光子）交換器 (Nvidia Spectrum-X / Quantum-X Photonics co-packaged optics)","technology",
  "hardware;silicon photonics;co-packaged optics;networking;tsmc",
  "Nvidia；台積電；Coherent；Corning；鴻海；Lumentum；矽品",
  "2025 年 3 月 GTC 發表矽光子交換器，官方稱比可插拔光模組省 3.5 倍電；合作夥伴含台積電（SoIC、COUPE 封裝）、Coherent、Corning、Lumentum、鴻海。光通訊從獨立模組走向與晶片同封裝，價值往晶圓代工與封裝端移動。（數字為廠商說法）",
  "",["https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories",
      "https://developer.nvidia.com/blog/how-industry-collaboration-fosters-nvidia-co-packaged-optics"])

# ---------- D4 海底電纜 ----------
e(1988,2002,"Global","United States; United Kingdom; France",45.00,-35.00,
  "第一條跨洋光纖海纜 TAT-8 (TAT-8, first transoceanic fiber-optic cable)","technology",
  "hardware;submarine cables;fiber optics;history",
  "AT&T；英國電信；法國電信；貝爾實驗室",
  "1988 年 12 月啟用，長約 5,846 公里，可同時承載約 4 萬通電話，約為前代銅纜十倍；2002 年停用，2025 年起被打撈回收。光纖海纜從此取代衛星成為洲際網路主幹，今天約 95% 洲際流量走海纜。（前史）",
  "",["https://ethw.org/Milestones:Trans-Atlantic_Telephone_Fiber-optic_Submarine_Cable_(TAT-8)_-_1988",
      "https://www.nokia.com/bell-labs/publications-and-media/publications/tat-8-the-first-transatlantic-optical-system/",
      "https://99percentinvisible.org/episode/672-transatlantic-fiber-optic-expialidocious/"])
e(2020,2026,"Sub-Saharan Africa","South Africa; Nigeria; Kenya; Egypt; United States",-33.92,18.42,
  "2Africa 環非洲海纜 (2Africa subsea cable)","program",
  "hardware;submarine cables;africa;connectivity;meta",
  "Meta（Facebook）；非洲與國際電信業者",
  "2020 年 5 月 Facebook 宣布與多家電信業者合建 3.7 萬公里海纜，連接非洲、中東與歐洲 23 國。雲端與社群平台業者從海纜「租用者」變成「建造者」，非洲沿岸國家的國際頻寬大增，但主幹路由由平台企業主導。",
  "",["https://engineering.fb.com/2020/05/13/connectivity/2africa/"])
e(2019,2020,"East Asia","China; United States",39.13,117.20,
  "華為海洋出售給亨通，改名華海通信 HMN (Huawei Marine sold to Hengtong, renamed HMN Tech)","other",
  "hardware;submarine cables;entity list;china;us-china rivalry",
  "華為；亨通光電；Global Marine Group；美國商務部",
  "華為 2019 年被列入實體清單後，出售華為海洋 51% 股權給亨通光電，Global Marine 出售 30%（估值 2.85 億美元）；2020 年 11 月改名 HMN Technologies。2021 年 12 月 HMN 也被美國列入實體清單。海纜建造業形成美（SubCom）、日（NEC）、法（ASN）與中國 HMN 的地緣分邊。",
  "S3-T151",["https://www.datacenterdynamics.com/en/news/amid-sanctions-huawei-plans-sell-its-submarine-cable-business-hengtong/",
             "https://www.submarinenetworks.com/en/nv/news/global-marine-completes-sale-of-30-stake-in-huawei-marine-networks-for-85-million",
             "https://convergedigest.com/us-adds-huawei-marine-networks-to/"])
e(2020,2023,"Global","Singapore; France; China; United States",1.29,103.85,
  "SEA-ME-WE 6 海纜合約從 HMN 轉給 SubCom (SEA-ME-WE 6 contract flipped from HMN Tech to SubCom)","other",
  "hardware;submarine cables;geopolitics;us-china rivalry;subcom",
  "SubCom；HMN Tech；美國國務院；美國進出口銀行；中國移動；中國電信；中國聯通",
  "路透 2023 年調查：聯盟 2020 年原口頭同意由 HMN 以約 5 億美元承建，美方以制裁警告施壓後重新招標，SubCom 在美國進出口銀行貸款支持下於 2022 年 2 月得標（約 6 億美元）；中國移動、中國電信退出聯盟。海纜供應商選擇成為大國角力場。",
  "",["https://www.lightreading.com/cable-technology/us-hardball-drove-chinese-vendor-from-huge-cable-project-reports",
      "https://techblog.comsoc.org/2023/05/28/geopolitical-tensions-in-asia-over-subsea-fiber-optic-cable-projects-u-s-intervened-to-flip-seamewe-6-contractor/",
      "https://www.zawya.com/en/opinion/economic-insights/us-and-china-wage-war-beneath-the-waves-over-internet-cables-wmxhpygc"])
e(2024,2024,"Middle East & North Africa","Yemen",13.50,42.80,
  "紅海海纜被貨輪錨拖斷 (Red Sea cables severed by Rubymar anchor)","disaster",
  "hardware;submarine cables;red sea;houthi;resilience",
  "胡塞武裝；Rubymar 貨輪；Seacom；HGC Global Communications",
  "2024 年 2–3 月，遭胡塞攻擊後沉沒的 Rubymar 拖錨，疑似切斷 AAE-1、EIG、Seacom、TGN-Gulf 四條海纜；HGC 稱影響紅海約 25% 流量。歐亞流量高度依賴紅海走廊，戰爭風險直接轉成網路韌性問題。",
  "",["https://ttnews.com/articles/anchor-severed-cables",
      "https://english.alarabiya.net/News/middle-east/2024/03/07/Houthi-sunk-ship-Rubymar-s-anchor-likely-severed-Red-Sea-internet-cables",
      "https://www.datacenterknowledge.com/outages/houthi-sunk-ship-seen-as-likely-cause-of-severed-red-sea-cables"])
e(2025,2026,"Global","India; Brazil; South Africa; United States",19.08,72.88,
  "Meta Waterworth 五大洲海纜計畫 (Meta Project Waterworth)","program",
  "hardware;submarine cables;ai infrastructure;india;brazil",
  "Meta；印度政府",
  "2025 年 2 月 Meta 宣布 5 萬公里、24 對光纖的自有海纜，連接美國、印度、巴西、南非等地，刻意避開紅海與南海等熱點；造價說法從「數十億」到逾 100 億美元不等。這是 Meta 第一條完全自有的海纜，平台企業直接掌握 AI 時代的國際主幹。",
  "",["https://engineering.fb.com/2025/02/14/connectivity/project-waterworth-ai-subsea-infrastructure/",
      "https://techcrunch.com/2025/02/14/meta-confirms-project-waterworth-a-global-subsea-cable-project-spanning-50000km",
      "https://spectrum.ieee.org/undersea-internet-cables-meta-waterworth"])

# ---------- D5 物流與灰色市場 ----------
e(2025,2025,"Southeast Asia","Singapore; Malaysia; China; United States",1.35,103.82,
  "新加坡伺服器詐欺案（疑含 Nvidia 晶片）(Singapore server fraud case linked to Nvidia chips)","lawsuit",
  "hardware;smuggling;export controls;singapore;malaysia",
  "新加坡檢方；Dell；美超微；三名被告；馬來西亞政府",
  "2025 年 2 月新加坡起訴三人，指其謊報最終用戶向 Dell、美超微購買伺服器並轉運馬來西亞，交易額約 3.9 億美元；媒體傳與 DeepSeek 有關，官方未證實。新加坡作為轉運樞紐，成為管制晶片流向中國的灰色通道。",
  "S3-T159",["https://www.scmp.com/news/asia/southeast-asia/article/3300526/3-men-singapore-charged-over-nvidia-server-fraud-linked-china",
             "https://www.thestar.com.my/aseanplus/aseanplus-news/2025/02/27/three-men-charged-with-fraud-in-singapore-case-allegedly-linked-to-nvidia-chips",
             "https://techcrunch.com/2025/03/13/singapore-grants-bail-for-nvidia-chip-smugglers-in-alleged-390m-fraud"])
e(2025,2025,"Southeast Asia","Malaysia; United States",2.92,101.69,
  "馬來西亞對美國 AI 晶片實施戰略貿易許可 (Malaysia requires permits for US-origin AI chips)","policy",
  "governance;hardware;export controls;transshipment;malaysia",
  "馬來西亞投資貿易及工業部（MITI）；美國商務部",
  "2025 年 7 月 14 日起，美國原產高效能 AI 晶片從馬來西亞出口、轉運、過境都須申請戰略貿易許可，依據《2010 年戰略貿易法》補漏條款。轉運國在美方壓力與關稅談判下接手執法負擔。",
  "S3-T159",["https://www.miti.gov.my/miti/resources/Media%20Release/[FINAL]%5FMITI%5FPress%5FStmt%5FMalaysia%5FRegulates%5FTrade%5Fof%5FUS%5FAI%5FChips%5F2025-07-14.pdf",
             "https://www.thestar.com.my/business/business-news/2025/07/14/miti-imposes-permit-requirement-on-us-origin-ai-chip-exports-to-close-regulatory-gaps",
             "https://techcrunch.com/2025/07/14/malaysia-will-require-trade-permits-for-u-s-ai-chips/"])
e(2025,2025,"North America","United States; China; Malaysia; Thailand; Singapore",29.76,-95.37,
  "美國司法部 GPU 走私起訴與「守門人行動」(US DOJ GPU smuggling cases and Operation Gatekeeper)","lawsuit",
  "hardware;smuggling;export controls;nvidia;china",
  "美國司法部；Hao Global；被告多人；Nvidia",
  "2025 年 8 月起訴兩名中國籍人士經新加坡、馬來西亞出貨；11 月起訴四人經馬來西亞、泰國轉運；12 月「守門人行動」查扣逾 5,000 萬美元 GPU，指該網絡出口或企圖出口至少 1.6 億美元 Nvidia 晶片，並把晶片重貼假標籤。走私路線顯示管制晶片經東南亞轉運的規模。",
  "S3-T159",["https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network",
             "https://www.justice.gov/opa/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence-technology",
             "https://www.aljazeera.com/economy/2025/8/6/us-charges-chinese-nationals-with-illegally-shipping-nvidia-chips-to-china"])

# ---------- E1 開發與營運 ----------
e(1992,1998,"North America","United States",38.92,-77.23,
  "MAE-East 交換點與北維吉尼亞「資料中心走廊」起源 (MAE-East and the origins of Data Center Alley)","institution",
  "datacenter;internet exchange;northern virginia;equinix;history",
  "MFS（MAE-East）；美國國家科學基金會；Equinix；勞登郡政府",
  "1992 年 MAE-East 網路交換點在維吉尼亞泰森斯角成立，後成為 NSF 四個網路接取點之一；1998 年前後 Equinix 在阿什本建中立機房，網路業者聚集。今日北維吉尼亞市場規模大於其後五大市場總和，勞登郡 2025 年核發逾 1,000 萬平方英尺資料中心建照。（前史）",
  "",["https://www.loudoun.gov/6408/Data-Centers-The-Loudoun-Story",
      "https://www.datacenterdynamics.com/en/analysis/upgrading-birthplace-commercial-internet/",
      "https://technical.ly/software-development/why-virginia-is-the-data-center-capital-of-the-us/"])
e(2021,2026,"Southeast Asia","Malaysia; Singapore",1.48,103.76,
  "柔佛資料中心熱潮 (Johor data center boom)","other",
  "datacenter;johor;singapore spillover;water;electricity",
  "柔佛州政府；馬來西亞國家能源公司（TNB）；AirTrunk；中資與美資業者",
  "新加坡 2019 年暫停新資料中心後需求外溢柔佛：DC Byte 估柔佛容量從三年前 10MW 升到 2024 年逾 1,500MW；Knight Frank 2026 年估運轉中 1,110MW、規劃中 8,542MW，空置率 0.7%。至 2024 年 12 月馬國 38 個案子簽了 5.9GW 供電合約，實際負載僅 405MW。電價與土地便宜，但用水與電網壓力落在柔佛。",
  "",["https://fortune.com/asia/2025/04/17/malaysia-ai-data-centers-johor/",
      "https://techrepublic.com/article/news-data-center-johor-apac-malaysia/",
      "https://kontinentalist.com/stories/data-centres-in-johor-singapore-batam"])
e(2020,2026,"Latin America & Caribbean","Mexico; United States",20.79,-100.05,
  "墨西哥克雷塔羅資料中心聚落 (Querétaro data center cluster)","other",
  "datacenter;water;drought;mexico;hyperscalers",
  "Microsoft；Google；Amazon；克雷塔羅州政府；CONAGUA",
  "2022 年以來微軟、Google、亞馬遜在克雷塔羅投資約 120 億美元（Context 另報科隆市約 100 億美元）；當地已乾旱約兩年，微軟取得每年 2,500 萬公升地下水權，相當科隆市公共與都市用水配額的 24%。州政府讓資料中心免提環評，業者與州府不公開用水量。",
  "",["https://www.context.news/ai/thirsty-data-centres-spring-up-in-water-poor-mexican-town",
      "https://business-humanrights.org/ja/最新ニュース/mexico-data-centre-industry-led-by-big-tech-raises-concerns-over-water-access-to-communities"])
e(2024,2026,"Europe","Spain; United States",41.65,-0.88,
  "AWS 在西班牙亞拉岡投資 157 億歐元 (AWS €15.7bn data center investment in Aragón)","program",
  "datacenter;spain;aragon;hyperscalers;investment",
  "Amazon Web Services；亞拉岡自治區政府",
  "2024 年 5 月 AWS 宣布在亞拉岡投資 157 億歐元（取代 2021 年 25 億歐元計畫），自治區政府稱十年內執行、為南歐最大科技投資；2026 年再加碼 180 億歐元，總計 337 億歐元。乾燥內陸以便宜土地與再生能源吸引雲端業者。",
  "",["https://aboutamazon.eu/news/job-creation-and-investment/aws-plans-to-invest-15-7-billion-in-spain-supporting-the-creation-of-17-500-jobs-annually-in-local-businesses",
      "https://www.rte.ie/news/business/2024/0522/1450582-amazon-web-servicess-spanish-investment",
      "https://www.aboutamazon.com/news/company-news/amazon-spain-investment"])
e(2025,2026,"South Asia","India; United States",17.69,83.22,
  "Google 在印度維沙卡帕特南建 AI 樞紐 (Google $15bn AI hub in Visakhapatnam)","program",
  "datacenter;india;ai hub;submarine cables;adani",
  "Google；Adani ConneX；Bharti Airtel；安得拉邦政府",
  "2025 年 10 月 Google 宣布五年投資 150 億美元在維沙卡帕特南建 1GW AI 資料中心，含海纜登陸與潔淨能源，為其美國以外最大投資；Adani ConneX 負責建設、Airtel 負責網路，2026 年 4 月動土。",
  "",["https://www.tribuneindia.com/news/india/google-to-invest-15-billion-in-ai-data-centre-capacity-in-indias-andhra",
      "https://analyticsindiamag.com/ai-news-updates/google-to-invest-15-billion-in-ai-data-centre-hub-in-andhra-pradesh-1",
      "https://www.adani.com/newsroom/media-releases/google-breaks-ground-on-india-ai-hub-launching-a-national-industrial-ecosystem"])
e(2024,2026,"Sub-Saharan Africa","Kenya; United Arab Emirates; United States",-0.88,36.30,
  "微軟與 G42 在肯亞建地熱資料中心 (Microsoft–G42 geothermal data center in Kenya)","program",
  "datacenter;kenya;geothermal;cloud region;g42",
  "Microsoft；G42；肯亞資訊通訊與數位經濟部",
  "2024 年 5 月宣布首期 10 億美元計畫，由 G42 在奧卡里亞（Olkaria）建以地熱供電的資料中心，承載 Azure 東非雲端區域，預計簽約後 24 個月內上線。非洲資料中心由海灣資本與美國雲端業者共同推動。",
  "",["https://news.microsoft.com/2024/05/22/microsoft-and-g42-announce-1-billion-comprehensive-digital-ecosystem-initiative-for-kenya/"])

# ---------- E2 營建與設備 ----------
e(2023,2026,"North America","United States",39.83,-98.58,
  "變壓器與開關設備短缺 (Transformer and switchgear shortage)","other",
  "datacenter;transformers;supply chain;grid equipment;lead times",
  "Wood Mackenzie；美國電力公司；變壓器製造商",
  "Wood Mackenzie 估 2025 年美國電力變壓器短缺 30%、配電變壓器短缺 10%；2025 年第二季調查電力變壓器交期平均 128 週、升壓變壓器 144 週；高壓斷路器 2023 年底交期約 151 週。資料中心與電網搶同一批設備，交期拉長、價格上漲。",
  "",["https://www.woodmac.com/news/opinion/mind-the-gap-tackling-supply-chain-challenges-in-the-electric-td-sector/",
      "https://www.eenews.net/articles/data-center-surge-is-driving-up-transformer-costs/",
      "https://eepower.com/market-insights/transformer-supply-chain-woes-persist-as-energy-demand-grows/"])
e(2023,2026,"North America","United States",39.04,-77.49,
  "維吉尼亞資料中心柴油備用發電機 (Diesel backup generators at Virginia data centers)","policy",
  "datacenter;diesel generators;air pollution;virginia;permits",
  "維吉尼亞州環境品質部（DEQ）；勞登郡居民；資料中心業者",
  "2024 年 11 月 DEQ 公開 177 張資料中心空污許可，勞登郡占 85 張；Technical.ly 分析全州逾 13,500 台備用發電機，近半在勞登郡。2023 年 DEQ 擬放寬電網緊急時使用，遭反對後縮限；2026 年起新申請須達 Tier 4 等級排放標準。",
  "",["https://virginiamercury.com/2024/11/13/virginia-environmental-regulators-make-info-on-data-center-operations-more-publicly-accessible/",
      "https://technical.ly/entrepreneurship/mapped-virginia-data-centers-thousands-of-backup-generators/",
      "https://www.williamsmullen.com/insights/news/legal-news/virginia-tightens-air-permitting-data-center-backup-generators-tier-4"])

# ---------- E3 選址與在地爭議 ----------
e(2024,2026,"North America","United States",35.06,-90.07,
  "xAI 曼非斯 Colossus 燃氣渦輪爭議 (xAI Colossus gas turbines, Memphis)","lawsuit",
  "datacenter;gas turbines;air pollution;environmental justice;memphis",
  "xAI；MZX Tech；NAACP；南方環境法律中心（SELC）；Earthjustice",
  "2025 年 6 月 SELC 代表 NAACP 寄出提告通知，指 xAI 在南曼非斯未取得許可運轉至少 35 具燃氣渦輪（逾 400MW）；2026 年 NAACP 就密西西比州 Southaven 的 27 具渦輪（供 Colossus 2）提告，10 月法院駁回 xAI 撤案聲請。黑人社區承擔空污，AI 公司取得快速供電。",
  "",["https://techcrunch.com/2025/06/18/xai-is-facing-a-lawsuit-for-operating-over-400-mw-of-gas-turbines-without-permits",
      "https://www.nbcnews.com/news/us-news/naacp-musk-xai-supercomputer-colossus-memphis-tennessee-rcna213490",
      "https://earthjustice.org/case/xai-illegal-gas-power-plant-data-center-colossus"])
e(2023,2026,"North America","United States",38.80,-77.60,
  "威廉王子郡數位門戶案重劃被判無效 (Prince William Digital Gateway rezoning voided)","lawsuit",
  "datacenter;zoning;community opposition;historic sites;virginia",
  "威廉王子郡監事會；開發商；Oak Valley 屋主協會；美國戰場信託",
  "占地約 2,100 英畝、鄰近馬納沙斯戰場的資料中心園區重劃案，2025 年 8 月被郡法院以公聽程序公告不當判無效，2026 年上訴法院維持，開發商撤回上訴。北維吉尼亞的擴張開始碰到程序與社區阻力。",
  "",["https://wtop.com/prince-william-county/2025/08/judge-voids-digital-gateway-rezoning-in-prince-william-county/",
      "https://virginiamercury.com/2026/04/08/va-court-of-appeals-stops-major-data-center-development-in-prince-william-county/",
      "https://www.battlefields.org/news/virginia-court-appeals-deals-blow-data-center-complex-threatening-manassas-battlefield"])
e(2025,2025,"North America","United States",32.22,-110.97,
  "土桑市議會否決 Project Blue 資料中心 (Tucson rejects Project Blue data center)","movement",
  "datacenter;water;community opposition;arizona;amazon",
  "土桑市議會；Beale Infrastructure；Amazon Web Services；當地居民",
  "2025 年 8 月 6 日土桑市議會 7 比 0 否決與亞馬遜有關的 290 英畝 Project Blue，主因居民擔心沙漠城市用水與用電；AWS 稱並無承諾，開發商稱是「錯失機會」，市長表示將限制未來資料中心。",
  "",["https://azluminaria.org/2025/08/06/tucson-city-council-rejects-project-blue-amid-intense-community-pressure/",
      "https://www.datacenterdynamics.com/en/news/residents-cheer-as-tucson-rejects-amazons-massive-project-blue-data-center-campus-in-arizona/",
      "https://www.democracynow.org/2025/8/7/headlines/tucson_city_council_votes_unanimously_to_reject_project_blue_a_proposed_data_center_linked_to_amazon"])
e(2026,2026,"Southeast Asia","Malaysia",1.44,103.60,
  "柔佛 Gelang Patah 居民抗議資料中心 (Gelang Patah residents protest data center, Johor)","movement",
  "datacenter;community opposition;water;dust;johor",
  "Gelang Patah 居民；資料中心業者",
  "Kontinentalist 2026 年報導：2026 年 2 月柔佛 Gelang Patah 居民抗議鄰近資料中心施工揚塵與用水壓力。新加坡外溢的資料中心，把在地負擔留在柔佛社區（單一來源，待查證）。",
  "",["https://kontinentalist.com/stories/data-centres-in-johor-singapore-batam"])

# ---------- E4 國家級布局 ----------
e(2021,2026,"East Asia","China",37.51,105.19,
  "東數西算工程 (Eastern Data, Western Computing)","policy",
  "datacenter;china;national computing hubs;renewables;regional policy",
  "國家發展和改革委員會；國家數據局；內蒙古、寧夏、甘肅、貴州等地政府",
  "2021 年 12 月發改委先公布內蒙古、寧夏、甘肅、貴州集群，2022 年 2 月正式啟動「8 大樞紐、10 大集群」，把不需低延遲的運算移往電力與土地便宜的西部。官方未公布總投資，TechRadar 引述約 61 億美元（待查證）。",
  "",["https://en.people.cn/n3/2022/0220/c90000-9960400.html",
      "https://www.sixthtone.com/news/1010207",
      "https://jamestown.org/program/energy-and-ai-coordination-in-the-eastern-data-western-computing-plan/"])
e(2025,2026,"Middle East & North Africa","United Arab Emirates; United States",24.45,54.38,
  "阿聯 Stargate UAE 與 5GW 美阿 AI 園區 (Stargate UAE and the 5GW UAE–US AI Campus)","program",
  "datacenter;uae;sovereign ai;stargate;g42",
  "G42；Khazna；OpenAI；Oracle；Nvidia；思科；軟銀",
  "2025 年 5 月川普訪問阿聯期間宣布：在 5GW 美阿 AI 園區內建 1GW Stargate UAE，首期 200MW 預計 2026 年上線；G42 旗下 Khazna 承建，2025 年 10 月稱三年內完成 1GW。阿聯以能源與資本換取美國晶片與模型。",
  "",["https://www.mediaoffice.abudhabi/en/technology/global-tech-alliance-launches-stargate-uae/",
      "https://www.businesswire.com/news/home/20250522084566/en",
      "https://www.thenationalnews.com/business/2025/10/16/g42-unit-khazna-targets-full-build-out-of-1gw-stargate-uae-project-in-three-years"])
e(2025,2026,"Europe","Norway; United Kingdom; United States",68.44,17.43,
  "挪威 Stargate Norway（納爾維克）(Stargate Norway near Narvik)","program",
  "datacenter;nordics;hydropower;stargate;arctic",
  "Nscale；Aker；OpenAI；Nvidia",
  "2025 年 7 月宣布在納爾維克附近 Kvandal 建 OpenAI 在歐洲第一座 Stargate，初期 230MW、可擴至 290MW，目標 2026 年底 10 萬顆 Nvidia GPU，以水力供電；Nscale 與 Aker 各 50% 合資，首期 20MW 各投入約 10 億美元。北歐以便宜潔淨電力和寒冷氣候吸引 AI 機房。",
  "S3-T141",["https://openai.com/index/introducing-stargate-norway",
             "https://www.techcrunch.com/2025/07/31/openai-to-launch-ai-data-center-in-norway-its-first-in-europe",
             "https://www.theregister.com/2025/07/31/norway_stargate_openai/"])

# ---------- F1 電力與電網 ----------
e(2021,2025,"Europe","Ireland",53.35,-6.26,
  "愛爾蘭都柏林資料中心接電暫停與 2025 新政策 (Ireland data centre grid moratorium and CRU connection policy)","policy",
  "energy;grid;ireland;dublin;moratorium",
  "愛爾蘭公用事業監管委員會（CRU）；EirGrid；資料中心業者",
  "資料中心用電占愛爾蘭全國從 2015 年 5% 升到 2023 年 21%、2024 年 22%，EirGrid 預測 2034 年達 31%；2021 年起都柏林地區實質暫停新接電。2025 年 12 月 12 日 CRU 新政策：新資料中心須自備等量發電或儲能，且 80% 年用電來自新增本國再生能源。",
  "",["https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/",
      "https://www.pinsentmasons.com/en-gb/out-law/news/irish-data-centres-power-national-grid-regulator",
      "https://kpmg.com/ie/en/insights/energy-utilities-telecoms/irelands-data-centre-policy-reset.html"])
e(2019,2025,"Southeast Asia","Singapore",1.35,103.82,
  "新加坡暫停新資料中心與綠色試點 (Singapore data centre moratorium and green pilot)","policy",
  "energy;singapore;moratorium;land;green data centres",
  "新加坡經濟發展局（EDB）；資訊通信媒體發展局（IMDA）；Equinix；Microsoft；AirTrunk；GDS",
  "新加坡 2019 年起暫停新資料中心（當時約占全國用電 7%），2022 年初解除並推出約 60MW 試點徵件，2023 年 7 月分配約 80MW 給四家業者；2025 年 12 月第二輪至少 200MW。土地與電力受限的城市國家，把需求推向柔佛與巴淡。",
  "",["https://www.edb.gov.sg/en/news-and-insights/four-data-centre-proposals-selected-as-part-of-pilot-data-centre-call-for-application",
      "https://www.datacenterdynamics.com/en/news/singapore-enters-pilot-phase-to-restart-data-center-development-will-accept-some-new-applications",
      "https://www.reedsmith.com/en/perspectives/2025/11/singapores-data-centre-expansion-jurong-island-sustainable-growth"])
e(2024,2029,"North America","United States",32.42,-91.75,
  "Entergy 為 Meta Hyperion 新建三座燃氣電廠 (Entergy gas plants for Meta's Hyperion data center)","policy",
  "energy;natural gas;utilities;louisiana;meta",
  "Entergy Louisiana；路易斯安那州公共服務委員會；Meta",
  "2025 年 8 月州公共服務委員會以 4 比 1 通過 Entergy 興建三座複循環燃氣電廠（約 2.3GW）與 500kV 輸電線，供應 Meta 在 Richland Parish 的 Hyperion 園區（滿載可達 5GW）；Meta 以最低帳單承擔電廠成本，反對者擔心 15 年後若撤離，電費由居民承擔。",
  "",["https://www.entergy.com/news/entergy-louisiana-receives-lpsc-approval-for-major-infrastructure-investments-to-support-metas-data-center-and-improve-reliability",
      "https://lailluminator.com/2025/08/20/entergy-meta/",
      "https://www.spglobal.com/energy/en/news-research/latest-news/natural-gas/082025-louisiana-regulators-approve-new-entergy-infrastructure-for-10-bil-meta-data-center"])

# ---------- 用電總量估計 ----------
e(2025,2025,"Global","",48.85,2.35,
  "IEA《能源與 AI》報告 (IEA Energy and AI report)","publication",
  "energy;electricity demand;data centres;projections;iea",
  "國際能源總署（IEA）",
  "IEA 2025 年 4 月估計：2024 年全球資料中心用電約 415TWh（全球 1.5%），基準情境 2030 年約 945TWh；2024 年美國占 45%、中國 25%、歐洲 15%。到 2035 年再生能源滿足約一半新增需求，天然氣增加約 175TWh（主要在美國）。與 LBNL 美國估計並列參照。",
  "",["https://www.iea.org/reports/energy-and-ai/executive-summary",
      "https://www.iea.org/news/ai-is-set-to-drive-surging-electricity-demand-from-data-centres-while-offering-the-potential-to-transform-how-the-energy-sector-works"])
e(2024,2024,"North America","United States",37.88,-122.25,
  "勞倫斯柏克萊國家實驗室 2024 美國資料中心用電報告 (LBNL 2024 US Data Center Energy Usage Report)","publication",
  "energy;electricity demand;data centers;united states;projections",
  "勞倫斯柏克萊國家實驗室（LBNL）；美國能源部",
  "2024 年 12 月發布：美國資料中心用電由 2014 年 58TWh 增至 2023 年 176TWh（全國 4.4%），2028 年估 325–580TWh（6.7%–12%）。與 IEA 全球數字口徑不同（IEA 估 2024 年美國占全球 415TWh 的 45%，約 187TWh），應並列呈現。",
  "",["https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report",
      "https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers",
      "https://newscenter.lbl.gov/2025/01/15/berkeley-lab-report-evaluates-increase-in-electricity-demand-from-data-centers/"])

# ---------- F2 核能 ----------
e(2024,2028,"North America","United States",40.15,-76.72,
  "三哩島一號機重啟供微軟（Crane 清潔能源中心）(Three Mile Island Unit 1 restart for Microsoft)","program",
  "energy;nuclear;ppa;microsoft;restart",
  "Constellation Energy；Microsoft；美國核能管制委員會（NRC）",
  "2024 年 9 月 Constellation 與微軟簽 20 年購電協議，重啟三哩島一號機（約 835MW），改名 Crane Clean Energy Center；Constellation 估需約 16 億美元資本支出，預計 2028 年上線，仍須 NRC 審查。科技公司的需求讓停役核電廠復活。",
  "",["https://www.constellationenergy.com/news/2024/Constellation-to-Launch-Crane-Clean-Energy-Center-Restoring-Jobs-and-Carbon-Free-Power-to-The-Grid.html",
      "https://www.sec.gov/Archives/edgar/data/1868275/000186827525000023/ceg-20241231.htm",
      "https://www.orrick.com/en/News/2024/10/Microsoft-Signs-20-Year-PPA-with-Constellation"])
e(2024,2035,"North America","United States",37.42,-122.08,
  "Google 與 Kairos Power 小型模組化反應爐協議 (Google–Kairos Power SMR agreement)","program",
  "energy;nuclear;smr;google;molten salt",
  "Google；Kairos Power",
  "2024 年 10 月 Google 簽下首份核能購電協議，向 Kairos 採購多座熔鹽小型反應爐、合計最多 500MW，首座目標 2030 年、2035 年前全部完成；TechCrunch 指出尚無商轉 SMR，2030 年時程「非常樂觀」。",
  "",["https://blog.google/outreach-initiatives/sustainability/google-kairos-power-nuclear-energy-agreement/",
      "https://techcrunch.com/2024/10/14/google-signed-a-deal-to-power-data-centers-with-nuclear-micro-reactors-from-kairos-but-the-2030-timeline-is-very-optimistic",
      "https://www.axios.com/2024/10/14/google-nuclear-deal-power-ai"])
e(2024,2039,"North America","United States",46.47,-119.33,
  "Amazon 投資 X-energy 與華盛頓州 SMR 計畫 (Amazon–X-energy–Energy Northwest SMR deal)","program",
  "energy;nuclear;smr;amazon;washington state",
  "Amazon；X-energy；Energy Northwest；Dominion Energy",
  "2024 年 10 月 Amazon 領投 X-energy 5 億美元，支持 Energy Northwest 在華盛頓州 Columbia 電廠旁建四座 80MW Xe-100（約 320MW，可擴至 960MW），雙方目標 2039 年前在美國上線逾 5GW；另與 Dominion 研議維吉尼亞 SMR。",
  "",["https://aboutamazon.com/news/sustainability/amazon-smr-nuclear-energy",
      "https://www.powermag.com/amazon-backs-massive-nuclear-smr-deployment-5-gw-with-x-energy-agreements-with-energy-northwest-dominion",
      "https://www.utilitydive.com/news/amazon-small-modular-reactor-deals-nuclear-dominion-x-energy-energy-northwest/730022/"])

# ---------- F3 再生能源與碳排 ----------
e(2024,2024,"Global","United States",37.42,-122.08,
  "Google 2024 環境報告：排放較 2019 年增 48% (Google 2024 Environmental Report: emissions up 48%)","publication",
  "energy;carbon emissions;net zero;google;supply chain",
  "Google",
  "Google 2023 年溫室氣體排放 1,430 萬噸 CO2e，比 2019 年高 48%、比 2022 年高 13%，主因資料中心用電（2023 年增 17%）與供應鏈製造硬體；2030 淨零目標面臨壓力。",
  "",["https://www.theregister.com/2024/07/02/google_datacenter_emissions/",
      "https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/070924-google-says-datacenters-ai-cause-its-carbon-emissions-to-rise-sharply",
      "https://www.dezeen.com/2024/07/04/google-emissions-jump-ai-energy-use-news/"])
e(2024,2025,"Global","United States",47.64,-122.13,
  "微軟 2024 環境報告：排放較 2020 年增 29% (Microsoft 2024 sustainability report: emissions up 29%)","publication",
  "energy;carbon emissions;scope 3;microsoft;construction",
  "Microsoft",
  "微軟 2024 年報告（FY2023）：範疇 1–3 總排放比 2020 年基準高 29.1%，範疇 1、2 降 6.3%，範疇 3 增 30.9%，主因興建更多資料中心（鋼材、水泥、晶片的隱含碳）；2025 年報告 FY2024 範疇 3 仍比基準高 26%。",
  "",["https://blogs.microsoft.com/on-the-issues/2024/05/15/microsoft-environmental-sustainability-report-2024/",
      "https://blogs.microsoft.com/on-the-issues/2025/05/29/environmental-sustainability-report/"])

# ---------- F4 用水 ----------
e(2019,2024,"Latin America & Caribbean","Chile; United States",-33.49,-70.71,
  "智利 Cerrillos Google 資料中心用水訴訟 (Google Cerrillos data center water case, Chile)","lawsuit",
  "energy;water;chile;environmental court;google",
  "Google；Cerrillos 市政府；聖地牙哥環境法院；MOSACAT 等社區團體",
  "Google 原揭露每日用約 760 萬公升自來水冷卻；2024 年 2 月聖地牙哥環境法院部分撤銷許可，要求納入氣候變遷與含水層影響；同年 9 月 Google 宣布暫停原 2 億美元計畫，改以氣冷重提。",
  "",["https://datacenterdynamics.com/en/news/chile-partially-reverses-google-data-center-permit-over-water-use-concerns",
      "https://www.pbs.org/newshour/world/google-to-pause-plans-for-big-data-center-in-chile-over-water-worries",
      "https://climatecasechart.com/non-us-case/municipality-of-cerrillos-google-data-center-v-evaluation-commission-of-the-metropolitan-region/"])
e(2023,2023,"Latin America & Caribbean","Uruguay; United States",-34.52,-56.28,
  "烏拉圭乾旱中的 Google 資料中心爭議 (Google data center controversy during Uruguay drought)","movement",
  "energy;water;drought;uruguay;google",
  "Google；烏拉圭環境部；Canelones 居民與環保團體",
  "2023 年烏拉圭遭逢約 74 年來最嚴重乾旱，蒙特維多自來水一度摻入含鹽水；Google 在 Canelones 的資料中心原估每日用水約 760 萬公升，引發抗議，後改採氣冷，法院並要求環境部公開用水資料。",
  "",["https://www.context.news/big-tech/in-latin-america-data-center-plans-fuel-water-worries",
      "https://news.mongabay.com/2023/11/the-cloud-vs-drought-water-hog-data-centers-threaten-latin-america-critics-say/",
      "https://bnamericas.com/en/news/google-reportedly-reformulating-uruguay-datacenter-plans"])
e(2023,2026,"Europe","Spain; United States",39.96,-4.83,
  "西班牙塔拉韋拉 Meta 資料中心用水爭議 (Meta data center water dispute in Talavera de la Reina)","movement",
  "energy;water;drought;spain;meta",
  "Meta；Tu Nube Seca Mi Río；卡斯蒂亞–拉曼查自治區政府；塔霍河流域管理局",
  "Meta 計畫在 Talavera de la Reina 的 Torrehierro 工業區建 191 公頃、約 10 億歐元的資料中心，經市網取用塔霍河水；用水估計從每年約 6.65 億公升到更高不等，Meta 未公開確切數字。在地團體 Tu Nube Seca Mi Río 以乾旱與保育鳥類為由反對。",
  "",["https://www.iagua.es/noticias/redaccion-iagua/meta-ultima-en-talavera-un-centro-de-datos-de-1-000-me-que-se-abastecera-de-agua-del-tajo-por-la-red-municipal",
      "https://www.xataka.com/magnet/meta-esta-a-punto-levantar-talavera-gigante-tecnologico-1-000-millones-usando-agua-tajo",
      "https://www.elsaltodiario.com/inteligencia-artificial/meta-centro-datos-agua-sequia"])

# ---------- G1 雲端業者資本支出 ----------
e(2025,2025,"North America","United States",47.64,-122.13,
  "微軟 2025 財年 800 億美元 AI 資料中心支出 (Microsoft $80bn AI data center spending in FY2025)","program",
  "capital;capex;hyperscalers;microsoft;data centers",
  "Microsoft；Brad Smith",
  "2025 年 1 月微軟總裁 Brad Smith 宣布 2025 財年（至 2025 年 6 月）將投入約 800 億美元建 AI 資料中心，過半在美國；2024 財年資本支出為 557 億美元。",
  "",["https://www.nbcnews.com/business/business-news/microsoft-expects-spend-80-billion-ai-enabled-data-centers-12-months-rcna186176",
      "https://fortune.com/2025/01/03/microsoft-president-ai-electricity-of-our-age-80-billion-spend/",
      "https://datacenterdynamics.com/en/news/microsoft-ai-data-center-80-billion"])
e(2024,2026,"North America","United States",37.39,-122.08,
  "四大雲端業者資本支出競賽 (Big Tech AI capex race)","other",
  "capital;capex;hyperscalers;ai infrastructure;investment",
  "Microsoft；Alphabet；Amazon；Meta",
  "Bloomberg 2024 年估四大科技公司當年 AI 相關支出約 2,000 億美元；2025 年 eMarketer 等估逾 4,000 億美元；Bloomberg 2026 年 2 月估 2026 年約 6,500 億美元（各家財年與口徑不同）。資本集中在少數美國企業，帶動晶片、電力、營建整條鏈。",
  "",["https://www.bloomberg.com/news/articles/2024-11-01/tech-giants-are-set-to-spend-200-billion-this-year-chasing-ai",
      "https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout",
      "https://www.bloomberg.com/news/articles/2026-02-06/how-much-is-big-tech-spending-on-ai-computing-a-staggering-650-billion-in-2026"])

# ---------- G2 主權基金與海灣資本 ----------
e(2024,2026,"Middle East & North Africa","United Arab Emirates",24.45,54.38,
  "阿布達比成立 AI 投資公司 MGX (Abu Dhabi launches MGX)","institution",
  "capital;sovereign wealth;uae;ai investment;mgx",
  "MGX；穆巴達拉（Mubadala）；G42；塔農親王（Sheikh Tahnoon）",
  "2024 年 3 月阿布達比 AI 與先進科技委員會成立 MGX，穆巴達拉與 G42 為創始夥伴，目標數年內管理資產逾 1,000 億美元（目標，非現有資金），投資 AI 基礎設施、半導體與應用；後成為 Stargate 股權出資者之一。",
  "",["https://www.mediaoffice.abudhabi/en/technology/abu-dhabi-launches-comprehensive-global-investment-strategy-on-artificial-intelligence/",
      "https://www.thenationalnews.com/business/technology/2024/03/11/abu-dhabi-sets-up-technology-investment-company-mgx-amid-ai-push",
      "https://www.bnnbloomberg.ca/abu-dhabi-targets-100-billion-aum-for-ai-investment-firm-1.2045183"])
e(2025,2026,"North America","United States; Japan; United Arab Emirates",32.45,-99.73,
  "Stargate 計畫宣布 (Stargate Project announced)","program",
  "capital;stargate;softbank;sovereign wealth;texas",
  "OpenAI；軟銀；Oracle；MGX；Crusoe；川普政府",
  "2025 年 1 月 21 日在白宮宣布，四年投入 5,000 億美元為 OpenAI 在美建 AI 基礎設施，首期 1,000 億；股權出資者為軟銀、OpenAI、Oracle、阿布達比 MGX，首座在德州阿比林由 Crusoe 興建。日本與海灣資本流入美國 AI 基建。",
  "",["https://openai.com/index/announcing-the-stargate-project/",
      "https://techcrunch.com/2025/01/21/openai-teams-up-with-softbank-and-oracle-on-50b-data-center-project",
      "https://www.aljazeera.com/news/2025/1/22/trump-announces-500bn-stargate-venture-to-build-up-ai-infrastucture"])
e(2025,2026,"Middle East & North Africa","Saudi Arabia; United States",24.71,46.68,
  "沙烏地 PIF 成立 Humain (Saudi PIF launches Humain)","institution",
  "capital;sovereign wealth;saudi arabia;nvidia;amd",
  "沙烏地公共投資基金（PIF）；Humain；Nvidia；AMD；Amazon Web Services",
  "2025 年 5 月 PIF 成立 Humain，首期採購 1.8 萬顆 Nvidia GB300，未來五年再增數十萬顆；AMD 承諾 100 億美元合作部署 500MW；目標 2030 年建 1.9GW 資料中心。石油資本轉進 AI 算力。",
  "",["https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia",
      "https://www.datacenterdynamics.com/en/news/saudi-arabian-ai-venture-humain-buys-18000-nvidia-gb300-chips-several-hundred-thousand-more-on-the-way/",
      "https://siliconangle.com/2025/05/13/nvidia-amd-amazon-cash-saudi-arabias-ai-hub-ambitions/"])

# ---------- G3 新興 GPU 雲與融資 ----------
e(2024,2024,"North America","United States",40.75,-74.00,
  "CoreWeave 75 億美元債務融資 (CoreWeave $7.5bn debt financing)","other",
  "capital;gpu financing;private credit;neocloud;coreweave",
  "CoreWeave；Blackstone；Magnetar；Carlyle；BlackRock",
  "2024 年 5 月 CoreWeave 取得 Blackstone 領頭、Magnetar 參與的 75 億美元債務融資，用於擴充 GPU 機隊以履行客戶合約；前一筆債務以自有 GPU 作擔保，此筆是否同樣以 GPU 抵押公司未回應（待查證）。私募信貸成為 GPU 雲的主要資金來源。",
  "",["https://www.blackstone.com/news/press/coreweave-secures-7-5-billion-debt-financing-facility-led-by-blackstone-and-magnetar/",
      "https://investors.coreweave.com/news/news-details/2024/CoreWeave-Secures-7-5-Billion-Debt-Financing-Facility-led-by-Blackstone-and-Magnetar/default.aspx",
      "https://www.theregister.com/2024/05/17/coreweave_debt_deal_with_investment"])
e(2025,2025,"North America","United States",40.71,-74.01,
  "CoreWeave 在那斯達克上市 (CoreWeave IPO)","other",
  "capital;ipo;neocloud;coreweave;nvidia",
  "CoreWeave；Nvidia；Microsoft",
  "2025 年 3 月以每股 40 美元上市、募資 15 億美元（原計畫規模縮小），Nvidia 下單 2.5 億美元撐場；招股書顯示微軟占 2024 年 19 億美元營收的 62%，2024 年底負債約 80 億美元。從加密挖礦轉型的 GPU 雲，風險集中在少數客戶與債務。",
  "",["https://www.axios.com/2025/03/28/coreweave-ipo",
      "https://www.nasdaq.com/articles/coreweave-closes-flat-first-day-trading",
      "https://techcrunch.com/2025/03/29/coreweave-co-founder-explains-how-a-closet-of-crypto-mining-gpus-led-to-a-1-5b-ipo"])
e(2025,2025,"North America","United States",32.42,-91.75,
  "Meta 與 Blue Owl 以 270 億美元債券融資 Hyperion (Meta–Blue Owl $27bn Hyperion financing)","other",
  "capital;private credit;bonds;off-balance-sheet;meta",
  "Meta；Blue Owl；PIMCO；BlackRock；Morgan Stanley",
  "2025 年 10 月 Meta 與 Blue Owl 成立合資公司（Blue Owl 80%、Meta 20%），發行約 273 億美元 A+ 級債券（PIMCO 為主要買家）興建路易斯安那 Hyperion 園區，Meta 租用並提供 16 年殘值保證；被稱為史上最大私募債。資料中心從資產負債表移出，風險轉給債券投資人。",
  "",["https://fortune.com/2025/10/31/metas-27-billion-bet-turns-ai-compute-into-wall-streets-hottest-new-investment/",
      "https://www.cliffordchance.com/news/news/2025/10/clifford-chance-advises-pimco-funds-on-investment-to-develop-metas-hyperion-data-center.html",
      "https://www.bisnow.com/national/news/data-center-capital-markets/meta-pushes-its-largest-data-center-project-off-its-books-with-27b-joint-venture-131490"])

# ---------- G4 投資審查 ----------
e(2024,2024,"Middle East & North Africa","United Arab Emirates; United States; China",24.45,54.38,
  "微軟 15 億美元投資 G42，G42 撤出華為設備 (Microsoft invests $1.5bn in G42 as G42 drops Chinese suppliers)","other",
  "capital;investment screening;uae;us-china rivalry;g42",
  "Microsoft；G42；美國商務部；阿聯政府",
  "2024 年 4 月微軟以 15 億美元取得 G42 少數股權與董事席位，交易附對美阿政府的安全保證；據報 G42 同意移除華為設備，並已於 2024 年 2 月出脫字節跳動等中國持股。海灣 AI 企業被迫在美中之間選邊。",
  "",["https://www.geekwire.com/2024/microsoft-invests-1-5b-in-g42-the-emirati-ai-holding-company-based-in-abu-dhabi/",
      "https://www.axios.com/2024/04/17/microsoft-ai-uae-g42-china",
      "https://fortune.com/2024/06/25/white-house-explains-microsoft-investment-uae-ai-champion-g42-pushed-out-huawei/"])
e(2024,2025,"East Asia","China; United States",39.90,116.40,
  "美國對外投資審查規則生效（AI、半導體、量子）(US Outbound Investment Security Program)","policy",
  "capital;outbound investment;ai;semiconductors;china",
  "美國財政部；中國、香港、澳門被投資企業",
  "財政部 2024 年 10 月 28 日公布最終規則，2025 年 1 月 2 日生效：美國人投資中國、香港、澳門從事半導體、量子、AI 系統的企業，部分禁止、部分須申報。資本流向也納入科技管制，與晶片出口管制配套。",
  "S3-T159",["https://home.treasury.gov/system/files/206/TreasuryDepartmentOutboundInvestmentFinalRuleWEBSITEVERSION.pdf",
             "https://www.clearygottlieb.com/news-and-insights/publication-listing/long-awaited-us-outbound-investment-regime-published-will-become-effective-january-2-2025",
             "https://www.hklaw.com/en/insights/publications/2025/01/outbound-investment-screening-rule-goes-into-effect"])
e(2025,2025,"North America","United States; United Arab Emirates; Saudi Arabia",38.90,-77.04,
  "CFIUS 放行 G42 投資 Cerebras 與對阿聯、沙烏地發 Nvidia 晶片許可 (CFIUS clears G42–Cerebras; chip licenses for UAE and Saudi)","policy",
  "capital;cfius;export licenses;uae;saudi arabia",
  "美國外國投資委員會（CFIUS）；美國商務部；G42；Humain；Cerebras",
  "參院銀行委員會少數黨報告稱 CFIUS 於 2025 年 3 月 31 日核准 G42 投資 Cerebras（該報告屬黨派觀點）；2025 年 10 月起商務部發放對阿聯的 Nvidia 許可，11 月聲明准 G42 與 Humain 各購相當於 3.5 萬顆 GB300，阿聯承諾對美等額投資。投資審查與晶片許可成為交換籌碼。",
  "",["https://www.banking.senate.gov/imo/media/doc/americannationalsecurityforsalebhuaminoritystaffreport.pdf",
      "https://commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports",
      "https://www.datacenterknowledge.com/data-center-chips/us-approves-some-nvidia-uae-sales-in-trump-ai-diplomacy-step"])

for i, r in enumerate(R, 1):
    r[0] = f"G2-{i:03d}"
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(H)
    w.writerows(R)
print(len(R))
from collections import Counter
print(Counter(r[9].split(";")[0] for r in R))
