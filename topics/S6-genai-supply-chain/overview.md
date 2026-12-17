# GenAI 產業鏈：從礦坑到電子廢棄物（overview）

> 第一輪（2026-12-17）：產業全貌。依使用者指示，先求廣、不求深，不做學術討論；暫不分期。
> 每段的數字都附資料年份與出處網址，不同估計並列；標「待查證」的還沒有找到足夠來源。事件見 `data/timeline.csv`（306 筆，`issue` 第一標籤對應下面各層）。

## 這條鏈長什麼樣

生成式 AI 常被想像成「雲端」上的軟體，但每一次對話背後，都是一條跨越許多國家的實體與勞動鏈。本主題把它拆成 13 層：

| 層 | `issue` 第一標籤 | 一句話 |
|---|---|---|
| A 礦產與上游材料 | `materials` | 稀土、鎵、鍺、銅、鈷、高純石英、氦、氖、矽晶圓、光阻、載板材料：開採分散在南方國家，精煉高度集中在中國，高階材料集中在日本 |
| B 半導體設備 | `equipment` | 微影、沉積、蝕刻、量測：荷蘭、美國、日本少數企業掌握，是出口管制的主要槓桿 |
| C 晶片設計與製造 | `chips` | 設計工具與 IP、AI 晶片、CUDA 生態、晶圓代工、HBM 記憶體、先進封裝：設計在美國，製造集中在台灣與韓國，封測延伸到東南亞 |
| D 伺服器、網路與物流 | `hardware` | 伺服器組裝、電源與散熱、光通訊、海底電纜、GPU 走私：台灣代工廠主導，組裝地點往墨西哥、東南亞、美國移動 |
| E 資料中心 | `datacenter` | 開發營運、營建設備、選址爭議、國家級布局：從北維吉尼亞到柔佛、克雷塔羅、海灣國家 |
| F 能源與水 | `energy` | 電網、天然氣、核能重啟、碳排、冷卻用水：負擔落在資料中心所在的社區與電網 |
| G 資本 | `capital` | 雲端業者資本支出、海灣主權基金、GPU 雲與債務融資、投資審查 |
| H 訓練資料 | `data` | 網路爬取、內容授權、書籍（含收購舊書掃描）、影音、使用者資料、在地語言語料、合成資料、評測基準、著作權訴訟 |
| I 勞動與人才 | `labor` | 資料標註、專家標註、內容審核、勞工組織、硬體鏈勞工、研究人才流動 |
| J 模型、雲端與應用 | `models` | 雲端平台、模型公司、開放權重、應用層、主權 AI、內容管制 |
| K 消費與社會 | `consumer` | 使用普及、AI 裝置、受衝擊的產業、搜尋與新聞、數位與語言落差 |
| L 汰換、回收與廢棄 | `waste` | 汰換週期、資產處置、電子廢棄物流向、回收與城市採礦 |
| M 跨段治理 | `governance` | 補貼、出口管制、關鍵礦產聯盟、AI 法、電子廢棄物規範（出口管制與礦產管制的事件放在各層，標 `governance`） |

## 貫穿各層的幾個模式（從本輪資料整理，供閱讀時對照）

- **集中與瓶頸**：鏈上許多環節只有一到幾家企業或一個國家能做（稀土精煉、EUV 微影、先進代工、HBM、ABF 載板、CoWoS 封裝）。瓶頸就是權力，也是脆弱點：颶風、戰爭、出口管制都能讓一個環節停擺。
- **價值和負擔分開落地**：設計、模型、雲端的價值主要累積在美國（及中國）企業；採礦污染、資料中心的電與水、標註與審核的低薪勞動、電子廢棄物，落在另一群地方。
- **武器化與反制**：美國管制晶片與設備，中國管制鎵、鍺、稀土；荷蘭、日本、韓國、馬來西亞被捲入；各國以補貼把製造拉回本土或盟友。
- **資料也是原物料**：訓練資料的取得形成新的產業：授權交易、書籍採購與掃描、資料仲介、標註平台，以及隨之而來的著作權訴訟與勞動爭議。
- **在地語言與主權 AI**：非英語國家以國家語料、主權算力和在地模型回應少數美中模型的集中。

## 和其他主題的分界

- 採礦衝突與電子廢棄物的一般環境正義史見 S1（例如 S1-T054 剛果鈷礦、S1-T057 Agbogbloshie、S1-T111 反 Lynas）。
- 半導體與晶片地緣政治的歷史見 S3（例如 S3-T120 台積電與代工模式、S3-T159 美國 2022 年出口管制、S3-T162 歐盟 AI 法）。本主題只寫和 AI 硬體鏈直接相關、或 GenAI 時代的部分，在 `linked_ids` 引用。

---

## A 礦產與上游材料

### A1 採礦
GenAI 的硬體從礦坑開始：晶片要稀土、錫鉭鎢金（3TG）、螢石，資料中心與電網要大量銅，電池與備援電力要鈷、鋰、鎳。稀土礦集中在中國內蒙古白雲鄂博，一般年份供應全球近一半稀土礦（2026，https://spectrum.ieee.org/china-rare-earth-minerals ）；重稀土愈來愈依賴緬甸克欽邦，2023 年輸中重稀土氧化物 41,700 噸（2024，https://globalwitness.org/en/press-releases/new-investigation-reveals-alarming-expansion-heavy-rare-earth-mining-myanmar-and-devastating-cost-communities-and-environment ）。剛果民主共和國約占全球鈷礦 76%（2024 年估計 22 萬／29 萬噸，USGS MCS 2025，https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-cobalt.pdf ）。銅方面，拉丁美洲開採全球近一半銅（2024，https://features.csis.org/copper-in-latin-america/ ），智利占比由 2010 年約 34%（542 萬／1,590 萬噸，USGS MCS 2012，https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/copper/mcs-2012-coppe.pdf ）降到 2025 年約 23%（估計 530 萬／2,300 萬噸，USGS MCS 2026，https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf ）。螢石 2025 年全球約 1,000 萬噸，中國約 600 萬噸、墨西哥與蒙古各約 150 萬噸（估計值，USGS MCS 2026，https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-fluorspar.pdf ）。利益多流向下游加工國與品牌企業，汙染、衝突與手工礦工的風險則留在克欽、加丹加、邦加島與巴拿馬等產地。

**區域補充（2026-12-17 第三輪）**：
- 巴西戈亞斯州的 Serra Verde 是巴西唯一的稀土生產者，產品原本全數出口中國；美國 DFC 2026 年以 5.65 億美元貸款加股權選擇權，試圖把這段上游原料拉進美國主導的供應鏈（2026，https://www.dfc.gov/media/press-releases/dfc-highlights-landmark-critical-minerals-investments-strengthen-us-national ；https://diariodocomercio.com.br/negocios/mineradora-terras-raras-brasileira-recebe-financiamento-maior-eua/）。（S6-T263）
- 智利以國營 Codelco 與 SQM 合組 NovaAndino Litio（2025 年 12 月成立），由國家共同掌控阿塔卡馬鹽湖鋰資源到 2060 年，是電池與儲能原料上游的國家化路線（2025，https://www.mining-technology.com/news/codelco-sqm-launch-novaandino-litio-jv-in-salar-de-atacama/）。（S6-T264）
- 智利約占全球銅礦產量 22%，Cochilco 把資料中心與 AI 列為銅的結構性需求來源；但 2026 年智利產量預估減少 2.0% 至 530 萬噸，受品位、水與能源限制（2026，https://www.cochilco.cl/web/download/1011/2026/15812/informe-de-tendencias-del-mercado-del-cobre-proyecciones-2026-2027-primer-trimestre-de-2026.pdf）。（S6-T265）
- 格陵蘭南部 Tanbreez 稀土礦 2025 年獲美國 EXIM 最高 1.2 億美元融資意向，此前美方曾遊說業主別賣給中國開發商，北極礦產被納入美國供應鏈布局（2025，https://www.mining-technology.com/news/exim-bank-120m-loan-rare-earths-greenland/）。（S6-T276）
- 納米比亞 Lofdal 是中國以外少數的重稀土（鏑、鋱）礦床，2026 年日本經 JOGMEC 招標由豐田通商加入開發，供應日本磁鐵產業（2026，https://finance.yahoo.com/news/namibia-critical-metals-taps-toyota-133000829.html）。（S6-T293）

### A2 精煉與分離
礦石要經過分離、精煉才能變成可用的元素與化合物，這一段比採礦更集中。中國掌握稀土分離與磁鐵製造，並自 2023 年起把鎵、鍺、銻、稀土逐步納入出口許可。2024 年中國占全球初級（低純度）鎵產量 99%（USGS MCS 2025，https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-gallium.pdf ；2023 年為 98%，USGS MCS 2024，https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-gallium.pdf ），中國約產全球 60% 的鍺（2023，Critical Raw Minerals Alliance 數字，經 NPR 報導，https://www.npr.org/2023/07/04/1185940293/china-imposes-export-controls-on-two-metals-used-in-semiconductors-and-solar-pan ）。鎵、鍺分別是鋁土礦提煉氧化鋁與鋅精煉的副產品，所以誰有大型冶煉業誰就有鎵、鍺。中國以外的分離能力很小：澳洲 Lynas 在馬來西亞關丹的重稀土產線年產能最多 1,500 噸（2025，https://www.argusmedia.com/en/news-and-insights/latest-market-news/2689170-lynas-produces-separated-heavy-rare-earths-in-malaysia ）。晶片級多晶矽則由德國 Wacker 與美國 Hemlock 供應約四分之三（SIA 2022，https://www.semiconductors.org/wp-content/uploads/2022/04/SIA-Comments-to-DHS-on-UFLPA.pdf ），太陽能級多晶矽最多 45% 來自新疆（待查證；美國勞工部 2021 年把中國多晶矽列入強迫勞動清單，https://www.dol.gov/newsroom/releases/ILAB/ILAB20210624 ）。精煉的汙染（包頭尾礦湖、關丹放射性廢料）是這一段最主要的在地負擔。

**區域補充（2026-12-17 第三輪）**：
- 印度 2025 年核准 7,280 crore 盧比補助，目標每年 6,000 公噸稀土永磁產能，以降低對進口磁鐵的依賴（2025，https://www.newsonair.gov.in/cabinet-approves-rare-earth-magnet-manufacturing-scheme）。（S6-T246）
- 澳洲政府以合計 16.5 億澳元貸款支持 Iluka 在 Eneabba 建整合式稀土精煉廠，年產 17,500 噸氧化物，預計 2027 年試運轉（2022–2024，https://wa.gov.au/government/announcements/australias-first-integrated-rare-earths-refinery ；https://announcements.asx.com.au/asxpdf/20241206/pdf/06cb7j6hn5gb5y.pdf）。（S6-T256）
- 沙烏地 Ma'aden 與 MP Materials 簽約探討在沙烏地建立採礦、分離、精煉到磁鐵的稀土供應鏈（2025，https://investors.mpmaterials.com/investor-news/news-details/2025/Maaden-and-MP-Materials-Collaborate-to-Establish-Full-Value-Chain-for-Rare-Earth-Magnetics/default.aspx），同年 11 月與美國國防部合資設精煉廠（2025，https://aviationweek.com/defense/supply-chain/pentagon-backed-jv-set-rare-earths-refinery-saudi-arabia）。（S6-T281）
- 南非 Phalaborwa 以化肥工業留下的 3,500 萬噸磷石膏回收磁鐵用稀土，美國 DFC 承諾 5,000 萬美元股權，預計 2028 年開始萃取（2026，https://www.pbs.org/newshour/nation/u-s-invests-in-project-to-remove-rare-earth-minerals-despite-differences-with-south-africa）。（S6-T294）

### A3 特殊原料
有些原料用量小，卻幾乎只有一兩個產地。高純石英：北卡羅來納州 Spruce Pine 兩家業者生產全球四分之三以上（2024，https://abcnews.go.com/US/wireStory/north-carolina-town-produces-quartz-needed-tech-products-114411372 ）。氖：微影雷射用氣體，戰前烏克蘭 Ingas、Cryoin 約占半導體級氖 45–54%（路透 2022 估計，另有 Bain 估俄烏合計約五分之二，https://www.cnbc.com/2022/03/25/russia-ukraine-war-laser-neon-shortage-threatens-semiconductor-industry.html ）。氦：卡達 Ras Laffan 約占全球 30–38%，2026 年遭伊朗攻擊停擺；南韓 2025 年 64.7% 氦進口來自卡達，台灣約三成（https://www.trendforce.com/news/2026/03/23/news-under-qatars-shadow-helium-crunch-hits-south-korea-harder-putting-samsung-sk-hynix-tsmc-in-spotlight/ ）。另有美國、俄羅斯 Amur 等氦源，但 Amur 受制裁與事故影響遠低於產能（2026，https://www.tomshardware.com/tech-industry/semiconductors/the-global-helium-shortage-is-a-direct-threat-to-chipmaking ）。氟化氫由螢石製成，日本業者曾供應南韓 44%（2019 年 1–5 月）。這一段的風險來自戰爭、天災與地理集中，負擔由產地社區（馬立波、Spruce Pine）先承受，再傳到全球晶圓廠。

### A4 半導體材料
晶圓廠每天消耗矽晶圓、光阻、特用氣體與化學品、光罩，封裝則需要 ABF 載板。這一段由日本企業主導：矽晶圓 SUMCO 與信越合計約 52%（TrendForce 2024，https://www.trendforce.com/news/?p=19238 ），其後是台灣環球晶、德國 Siltronic、南韓 SK Siltron；光阻 JSR 約 27%、日本業者合計約九成（Nomura 估計，Digitimes 2024，https://apps.digitimes.com/news/a20240419PD204.html ；ArF 光阻另有 JSR 39%、信越 37% 的估計）；ABF 增層膜味之素約 95%（2026 媒體估計，https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator ）。2019 年日本對韓管制前，南韓光阻進口 91.9% 來自日本（2019 年 1–4 月，韓國貿易協會 KITA 數字，經 https://wccftech.com/semiconductor-import-south-korea-critical/ ），氟化聚醯亞胺約 94%（待查證）。材料的高利潤留在日本化學與材料企業；日本政府更以 JIC 收購 JSR 直接持有。各國也用補助把材料廠拉到本土，例如環球晶德州廠獲《晶片法》4.06 億美元（2025，https://evertiq.com/design/2025-05-21-globalwafers-opens-texas-wafer-plant-announces-major-expansionr ）。

## B 半導體設備

### B1 微影
微影把電路圖案「印」到晶圓上，是最難、最貴的設備。最先進的 EUV 曝光機全球只有荷蘭 ASML 能製造；ASML 2024 年營收逾 300 億美元，居設備商第一（CINNO，https://m.thepaper.cn/newsDetail_forward_30298973 ）。EUV 的關鍵模組來自少數夥伴：德國蔡司 SMT（Oberkochen）是光學元件唯一供應商，蔡司產能直接限制 ASML 出貨量（Tom's Hardware 2026 引述 ASML 2025 年報，https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output ；ASML 稱蔡司供應其全部鏡頭，https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain ）；光源來自 2013 年收購的美國 Cymer（聖地牙哥），雷射來自德國 Trumpf。一台 High-NA EUV 估約 3.8–4 億美元，約為一般（Low-NA）EUV 機台的兩倍（2024 媒體估計，https://www.tomshardware.com/tech-industry/intel-has-championed-high-na-euv-chipmaking-tools-but-costs-and-other-limitations-could-delay-industry-wide-adoption-report ）。因為高度集中，微影成為美荷日出口管制的核心；利益集中在荷蘭 Brainport 與德國供應聚落。

### B2 沉積、蝕刻、量測
晶片要經過數百道沉積、蝕刻、清洗、量測步驟。2024 年設備商排名依序為 ASML、美國應用材料（約 250 億美元）、Lam Research、日本東京威力科創、KLA，前五大合計近 900 億美元、約占前十大的 85%（CINNO 2024，https://m.thepaper.cn/newsDetail_forward_30298973 ）。全球設備銷售 2024 年 1,171 億美元，中國以 496 億美元居首，中、韓、台合計 74%（SEMI 2025，https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-surged-to-117-billion-dollars-in-2024-semi-reports ）。中國同時是最大市場與管制對象：東京威力科創 2024 會計年度第三季（2023 年 10–12 月）營收 4,636 億日圓，46.9% 來自中國（TrendForce 2024，https://www.trendforce.com/news/2024/02/16/news-overview-of-the-latest-financial-reports-from-the-top-five-equipment-giants-amid-the-intense-us-china-tech-war/ ）。設備的價值集中在美國、日本、荷蘭三國；出口管制讓三國政府握有決定誰能蓋先進晶圓廠的槓桿。

### B3 設備零組件供應商
設備大廠本身只做系統整合，大部分零件外包。ASML 稱供應商製造其機台物料成本約 80%（2023，https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain ），供應商家數約 5,000 家（待查證）；荷蘭 VDL ETG 與 ASML 合作數十年，為其設計製造晶圓傳送等模組（https://www.vdletg.com/en/markets/semiconductor-industry ）。美國 MKS、Ichor 等提供真空、氣體輸送、電源等子系統，Ichor 在新加坡、馬來西亞設有據點（https://www.ichorsystems.com/locations ）。近年地緣政治與成本推動零組件生產東移：MKS 2026 年在檳城開設投資逾 4 億令吉的工廠（https://www.mida.gov.my/media-release/mks-celebrates-opening-of-supercenter-factory-in-malaysia-strengthening-semiconductor-manufacturing-capabilities/ ），VDL 擴展到新加坡與越南、Neways 到馬來西亞（2025，https://www.techzine.eu/news/infrastructure/133009/asml-chain-moves-en-masse-to-southeast-asia-a-sign-of-things-to-come ）。這一段把就業帶到東南亞，但設計與核心技術仍留在荷、美、德、日。各零組件廠的市占缺乏公開數字（見 STATUS.md 附錄 B）。

### B4 中國國產設備
美國、荷蘭、日本 2022–2024 年陸續限制先進設備出口後，中國以國家基金與採購政策扶植國產設備。北方華創 2024 年營收 298 億人民幣（年增 35.1%，公司業績快報，https://static.cninfo.com.cn/finalpage/2025-04-08/1223023086.pdf ），排名全球第六，是唯一進入前十的中國廠（CINNO，經 SCMP 2025 報導，https://www.scmp.com/tech/big-tech/article/3302104/chinas-naura-climbs-ranks-worlds-top-chipmaking-equipment-suppliers ）；其他中國設備商 2024 年營收也創新高（https://www.trendforce.com/news/2025/01/23/news-chinese-semiconductor-equipment-manufacturers-set-new-records/ ，僅見標題摘要）。弱點在微影：上海微電子 2022 年被列入實體清單，宣稱的 28 奈米曝光機能否量產未獲證實；與華為相關的新凱來（SiCarrier）2025 年展出多種設備，但未見微影機（https://www.tomshardware.com/tech-industry/chinas-sicarrier-challenges-u-s-and-eu-with-full-spectrum-of-chipmaking-equipment-huawei-linked-firm-makes-an-impressive-debut ）。中國設備國產化率缺乏可靠公開數字（見 STATUS.md 附錄 B）。這一段的成本由中國政府補助與國內晶圓廠的良率風險承擔，同時壓縮美日荷設備商在中國的營收。

## C 晶片設計與製造

### C1 EDA 與 IP
設計晶片要用電子設計自動化（EDA）軟體與現成的矽智財（IP）。EDA 由美國 Synopsys、Cadence 與德國 Siemens EDA 三家主導，三家 2024 年合占中國 EDA 市場 78%，本土華大九天約 6%（Omdia 2025，https://omdia.tech.informa.com/om129004/china-semiconductor-market-brief--march-2025 ，原頁被擋，數字僅見搜尋摘要，待查證；其他估計為三家逾八成、華大九天約 5–6%）；全球合占八成五以上（SemiAnalysis 2026 估計，含 Ansys，付費頁僅見摘要）。Synopsys、Cadence 年營收約 16%、12% 來自中國（2025，https://www.tomshardware.com/tech-industry/semiconductors/white-house-lifts-chip-design-export-ban-on-china-in-exchange-for-rare-earth-materials-compromise-export-licences-for-eda-software-sales-no-longer-required ）。處理器指令集方面，英國 Arm（2016 年起屬日本軟銀）授權給幾乎所有手機與雲端自研 CPU；開放的 RISC-V 2020 年把總部遷往瑞士，中國企業積極採用，有估計占核心出貨約一半（Asia Times 2025，https://asiatimes.com/2025/03/china-all-in-on-risc-v-open-source-chip-design/ ）。這一段是美國最有效的管制槓桿之一，2025 年 EDA 曾與稀土互換。

### C2 AI 晶片設計
AI 晶片設計是整條供應鏈利潤最高的環節。NVIDIA 2023 年拿下 GPU 加速器營收約 97%（Dell'Oro），2023 年資料中心 GPU 出貨市占約 98%（TechInsights）；2026 年估計仍約 70%（https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia ）。AMD 是主要 GPU 對手。雲端業者自研晶片：Google TPU、Amazon Trainium、Microsoft Maia、Meta MTIA，多與 Broadcom、Marvell 合作；Broadcom 據估占客製 AI 加速器七成以上（同上，2026 估計）。台灣的 ASIC 設計服務公司世芯 2024 年營收 16.2 億美元、86% 來自北美（公司新聞稿 2025-03-28，https://markets.financialcontent.com/postgazette/article/gnwcq-2025-3-28-alchip-technologies-sets-2024-financial-records ），另有台積電轉投資的創意電子。中國受出口管制後，華為昇騰與寒武紀補位；華為 AI 處理器營收 2025 年估約 75 億美元（https://www.tomshardware.com/tech-industry/huawei-expects-12-billion-in-ai-chip-revenue-this-year-as-nvidias-china-market-share-hits-zero ）。設計利潤集中在美國；晶片實際由台灣代工、韓國供應記憶體、東南亞封測。

### C3 軟體生態
硬體之外，開發者寫程式所用的平台決定客戶能否轉換供應商。NVIDIA 2006 年推出 CUDA，至 2026 年稱有逾 1,100 萬開發者、逾 1,000 個 CUDA-X 函式庫（https://blogs.nvidia.com/blog/20-years-cuda/ ），這是 NVIDIA 市占難以撼動的主因。替代方案包括 AMD ROCm、Linux 基金會支持的 UXL Foundation（成立年份各來源不一），以及中國的華為 CANN（2025 年開源，https://www.tomshardware.com/tech-industry/artificial-intelligence/huawei-is-making-its-ascend-ai-gpu-software-toolkit-open-source-to-better-compete-against-cuda ）與阿里平頭哥的開源堆疊（https://thenextweb.com/news/alibaba-t-head-sail-open-source-nvidia-cuda-alternative ）。分析指出改寫程式、效能不確定與失去最佳化函式庫的轉換成本很高（https://www.tomshardware.com/tech-industry/artificial-intelligence/fragmented-ecosystems-and-limited-supply-why-china-cannot-break-free-from-nvidia-hardware-for-ai ）。這一段沒有工廠，但掌控力不輸硬體：使用者被綁在單一供應商，中國則因管制被迫另建一套生態。各平台開發者人數缺乏可比較的公開數字。

### C4 晶圓代工
晶圓代工把設計變成實體晶片。台積電 2025 年第二季占全球代工營收 70.2%，三星 7.3%、中芯 5.1%、聯電 4.4%、格羅方德 3.9%（TrendForce，https://www.trendforce.com/presscenter/news/20250901-12691.html ），最先進的 AI 晶片幾乎全在台灣製造。各國以補助爭取設廠：美國《晶片法》給台積電亞利桑那最高 66 億美元直接補助（2024，https://www.nist.gov/chips/tsmc-arizona-phoenix ），台積電在美投資承諾由 2025 年 1,650 億美元增至 2026 年 2,650 億美元（https://www.phoenix.gov/newsroom/ced-news/tsmc-announces-additional--100-billion-investment-in-arizona.html ）；日本補助熊本兩廠約 1.2 兆日圓（一廠最多 4,760 億、二廠 7,320 億日圓，2024，https://www.digitimes.com/news/a20240226VL206.html ）、Rapidus 累計最多 2.454 兆日圓（2026，https://www.nippon.com/en/news/yjj2026041100344 ）；德國補助德勒斯登 ESMC 50 億歐元（https://digital-strategy.ec.europa.eu/en/news/commission-approves-eu5-billion-german-state-aid-measure-support-esmc-setting-new-semiconductor ）。英特爾、三星也在推 2 奈米級製程；中國中芯在無 EUV 下做出 7 奈米級晶片。代工利潤集中於台積電，用水、用電與土地壓力則落在新竹、台南、熊本菊陽町、亞利桑那等廠址。

**區域補充（2026-12-17 第三輪）**：
- 以色列以 32 億美元補助英特爾在 Kiryat Gat 的 250 億美元晶圓廠擴建，補助占投資 12.8%（2023，https://aljazeera.com/news/2023/12/26/israel-grants-intel-3-2bn-for-largest-ever-25bn-chip-plant-investment）。（S6-T280）

### C5 記憶體
AI 加速器需要高頻寬記憶體（HBM），把多層 DRAM 堆疊後與 GPU 封在一起。HBM 只有三家量產：依 Counterpoint 營收市占，2025 年第二季 SK 海力士 64%、美光 21%、三星 15%；2026 年第三季變為 44%、21%、35%（https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share ）。生產集中在南韓與美光的日本廣島等廠；美光廣島擴建獲日本最多 5,000 億日圓補助（2026，https://www.trendforce.com/news/2026/07/06/news-micron-breaks-ground-on-hiroshima-fab-expansion-scaling-1%ce%b3-dram-and-hbm-output-as-equipment-set-for-2h28/ ）。中國長鑫存儲 DRAM 市占由 2025 年第二季 4% 升至 2026 年約 9–10%，HBM3E 良率約 20–30%（https://www.trendforce.com/news/2026/10/28/news-cxmt-reportedly-ships-hbm3e-samples-eyes-production-within-2-months-despite-20-30-yields/ ）。HBM 擠占一般 DRAM 產能（美光稱約 3:1 換算），使手機、電腦記憶體漲價，消費者間接分擔 AI 熱潮的成本。

### C6 先進封裝與測試
晶片做好後要封裝、測試；AI 晶片需要 CoWoS 等 2.5D／3D 先進封裝把 GPU 與 HBM 整合。台積電 CoWoS 產能 2025 年目標每月約 75,000 片、約為 2024 年兩倍（https://www.trendforce.com/news/2025/01/02/news-tsmc-set-to-expand-cowos-capacity-to-record-75000-wafers-in-2025-doubling-2024-output/ ），仍供不應求。外包封測（OSAT）由台灣日月光居首，2024 年營收 185.4 億美元，占前十大封測廠合計營收（415.6 億美元）近 45%；其後為美國 Amkor（源自韓國，63.2 億美元）、中國長電科技（50 億美元）等（TrendForce 2025，https://www.trendforce.com/presscenter/news/20250513-12577.html ）。東南亞是封測重鎮：檳城有英特爾、日月光等廠，日月光在馬來西亞廠房將由約 100 萬增至 340 萬平方英尺（2025，https://www.trendforce.com/news/2025/10/22/news-chip-packaging-giant-ase-to-acquire-adis-penang-plant-expand-southeast-asia-footprint-by-1h26/ ）；Amkor 越南北寧廠規劃至 2035 年投資 16 億美元（https://www.trendforce.com/news/2023/10/13/news-amkors-vietnam-plant-meets-high-end-semiconductor-demand-as-advanced-packaging-thrives/ ）；三星據報也在越南加碼封裝。美國則補助 Amkor 亞利桑那與 SK 海力士印第安納封裝廠。封測勞力較密集、利潤較低，過去多放在東南亞與中國；AI 先進封裝則因技術門檻回流台灣與美國。

**區域補充（2026-12-17 第三輪）**：
- 印度以政府補貼七成的方式吸引美光在古吉拉特 Sanand 建記憶體封測廠，美光出資最多 8.25 億美元、兩期總額最多 27.5 億美元（2023，https://deshgujarat.com/2023/06/22/micron-technology-announces-825-million-investment-for-semiconductor-facility-in-gujarat）。（S6-T244）
- 哥斯大黎加有英特爾在西半球唯一的封裝測試廠（2020 年重啟、2022 年近 4,000 名員工），美國以 CHIPS 法 ITSI 基金（五年 5 億美元）把中美洲納入封測「近岸」布局（2024，https://www.rvo.nl/sites/default/files/2024-04/Semiconductor%20Supply%20Chain%20Opportunities%20Costa%20Rica.pdf）。（S6-T270）

## D 層　伺服器、網路與物流

### D1 伺服器組裝

把 GPU、CPU、記憶體、主機板、電源、散熱組成整櫃 AI 伺服器（如 Nvidia GB200 NVL72），屬代工（ODM／EMS）產業。主要廠商是台灣的鴻海、廣達、緯創（緯穎）、英業達，以及美國的美超微。鴻海自估 2024 年 AI 伺服器全球市佔 40%，2023 年為 30%（https://www.malaymail.com/news/money/2024/05/31/foxconn-eyes-40pc-global-ai-server-market-share/137408）。DigiTimes 估台灣占全球 AI 伺服器約 90%；經濟部則稱台灣生產全球 83% 的伺服器，兩者口徑不同（https://www.yahoo.com/tech/taiwan-produces-90-worlds-ai-150859911.html）。TrendForce 估 2024 年全球伺服器出貨約 1,365 萬台，AI 伺服器約占 12.1%，約 165 萬台（https://iconnect007.com/article/139823/global-server-shipments-expected-to-increase-by-205-in-2024-with-ai-servers-accounting-for-around-121/139820/design）。組裝地點從中國移往台灣、越南、泰國（廣達 2024 年擴建泰國廠，https://www.trendforce.com/news/2024/11/05/news-taiwanese-ai-supply-chain-expands-in-southeast-asia-amid-investments-from-csps/），再往墨西哥（鴻海瓜達拉哈拉 GB200 廠，2024 年宣布，https://mexiconewsdaily.com/business/foxconn-nvidia-mexico-superchip-plant ；投資額約 9 億美元為 Bloomberg 引述哈利斯科州長，待查證）和美國德州（Nvidia 2025 年宣布，https://blogs.nvidia.com/blog/nvidia-manufacture-american-made-ai-supercomputers-us/）。組裝毛利薄，價值集中在晶片設計與晶圓代工；組裝國主要拿到就業，同時承擔關稅與地緣風險。

### D2 零組件（PCB、電源、散熱）

AI 伺服器需要高層數 PCB、高功率電源和液冷系統。PCB 方面，泰國 BOI 統計 2022 年到 2025 年 6 月有 180 件 PCB 投資案，總額逾 2,000 億泰銖（Nation Thailand 2025，https://nationthailand.com/business/investment/40056642 ）；2022 年後不到三年，近 60 家中國與台灣 PCB 廠在泰國設廠，例如欣興、臻鼎、深南、勝宏（https://www.nationthailand.com/business/tech/40054942）。電源方面，台達與光寶是要角：台達泰國 AI 相關產品在 2025 年第二季占營收 42%，公司預估年底升至一半（https://www.japantimes.co.jp/business/2025/08/14/tech/thailand-delta-ai-boom）。散熱方面有台灣的奇鋐、雙鴻和美國的 Vertiv。Vertiv 2024 年與 Nvidia 推出單櫃 132kW 的參考設計（https://investors.vertiv.com/news/news-details/2024/Vertiv-Codevelops-with-NVIDIA-Complete-Power-and-Cooling-Blueprint-for-NVIDIA-GB200-NVL72-Platform/default.aspx）。單櫃功率大增，散熱與電源廠商的地位因此提升。PCB 製程用水量大、廢水多，這些負擔隨產能轉移到泰國。奇鋐、雙鴻的市佔數字未查到公開來源（見 STATUS.md 附錄 B）。

### D3 網通與光通訊

GPU 之間要靠交換器與光模組高速互連。800G 以上光模組的主要供應商是中國的中際旭創、新易盛，以及美國的 Coherent、Lumentum。市佔沒有可核對的公開數字（常見的「中際旭創占 Nvidia 光模組採購過半」「龍頭中國廠占 800G–1.6T 全球 23.4%」都找不到原文，待查證；TechInsights 2026 年只稱中際旭創為高速光模組的主導供應商，https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint ）。TrendForce 估 800G 以上模組占全球光模組出貨的比重從 2024 年 19.5% 升到 2026 年逾 60%，並預期中際旭創與新易盛拿下 Google 800G 以上訂單近八成（2026，https://www.trendforce.com/presscenter/news/20260210-12919.html ）；AI 光模組市場由 2025 年 165 億美元增至 2026 年 260 億美元（TrendForce 2026，https://www.trendforce.com/presscenter/news/20260420-13017.html ）。中際旭創為避開美中管制風險，在泰國設廠供應北美。下一步是矽光子與共同封裝光學（CPO）：Nvidia 2025 年發表的交換器由台積電封裝（https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories），價值可能從模組廠移向晶圓代工與封裝。

**區域補充（2026-12-17 第三輪）**：
- 以色列是 AI 資料中心網通的研發重鎮：Nvidia 以約 69 億美元收購 Yokneam 的 Mellanox，其 InfiniBand 與乙太網路產品用於全球過半最快超級電腦（2019，https://nvidianews.nvidia.com/news/nvidia-to-acquire-mellanox-for-6-9-billion）。（S6-T279）

### D4 海底電纜與骨幹網路

約 95% 的洲際網路流量走海纜（99% Invisible，2026，https://99percentinvisible.org/episode/672-transatlantic-fiber-optic-expialidocious/）。1988 年 TAT-8 開啟光纖海纜時代。製造與鋪設由少數廠商寡占：美國 SubCom、日本 NEC、法國 ASN，以及中國 HMN（前身為華為海洋，2020 年轉給亨通，https://www.datacenterdynamics.com/en/news/amid-sanctions-huawei-plans-sell-its-submarine-cable-business-hengtong/）。過去由電信聯盟出資，現在 Google、Meta、Microsoft、Amazon 控制約一半頻寬，並自建纜線，例如 2Africa（2020，37,000 公里，23 國，https://engineering.fb.com/2020/05/13/connectivity/2africa/ ）和 Waterworth（2025，50,000 公里，https://engineering.fb.com/2025/02/14/connectivity/project-waterworth-ai-subsea-infrastructure/）。海纜也是地緣戰場：美方施壓讓 SEA-ME-WE 6 改由 SubCom 承建（https://www.lightreading.com/cable-technology/us-hardball-drove-chinese-vendor-from-huge-cable-project-reports）；2024 年紅海斷纜影響當地約 25% 流量（https://ttnews.com/articles/anchor-severed-cables）。沿線國家獲得頻寬，但路由與所有權集中在美國平台企業手上。

**區域補充（2026-12-17 第三輪）**：
- 東密克羅尼西亞電纜長約 2,250 公里，由澳、日、美贈款、NEC 承建，2026 年完工，連接吉里巴斯、諾魯與密克羅尼西亞（2026，https://www.submarinenetworks.com/en/systems/trans-pacific/emcs/nec-completes-construction-of-emcs）。（S6-T259）
- 北歐推動的 Polar Connect 計畫規劃一條約 1 萬公里、穿越北極海的海底電纜，由歐盟 CEF Digital 共同出資調查，目的是繞過紅海與麻六甲等咽喉點（2024，https://digital-strategy.ec.europa.eu/en/news/study-northern-eu-gateways-project-northern-eu-gateways）。（S6-T278）
- 埃及是歐亞海纜的咽喉：Telecom Egypt 估計 17% 網路流量經埃及，過境價格據報比其他路線高 50%，Google 因此傳出 Blue-Raman 繞道計畫（2021，https://www.middleeasteye.net/news/google-egypt-suez-digital-internet-flow-change-middle-east）。（S6-T286）
- 奈及利亞的國際頻寬越來越依賴美國業者自建海纜：Google Equiano 2022 年登陸拉哥斯，容量約為該區既有海纜 20 倍（2022，https://blog.google/intl/en-africa/company-news/inside-google/equianos-next-stop-is-in-nigeria/）。（S6-T303）

### D5 物流與灰色市場

美國 2022 年起限制先進 GPU 出口中國，管制晶片因此經第三地轉運，新加坡、馬來西亞、泰國都在路線上。新加坡 2025 年起訴三人，指其騙購 Dell、美超微伺服器並轉運馬來西亞，交易額約 3.9 億美元（https://www.scmp.com/news/asia/southeast-asia/article/3300526/3-men-singapore-charged-over-nvidia-server-fraud-linked-china ；https://www.thestar.com.my/tech/tech-news/2025/03/13/singapore-prosecutors-say-us-server-fraud-case-involves-390-million-of-transactions ）。美國司法部 2025 年 12 月的「守門人行動」查扣逾 5,000 萬美元 GPU，並指該網絡涉及至少 1.6 億美元的晶片（https://www.justice.gov/opa/pr/us-authorities-shut-down-major-china-linked-ai-tech-smuggling-network）。馬來西亞 2025 年 7 月起，對美國原產 AI 晶片的出口、轉運與過境實施許可制（https://www.miti.gov.my/miti/resources/Media%20Release/[FINAL]%5FMITI%5FPress%5FStmt%5FMalaysia%5FRegulates%5FTrade%5Fof%5FUS%5FAI%5FChips%5F2025-07-14.pdf）。灰色市場的利潤落在中間商；執法成本與外交壓力則落在轉運國。走私總量沒有可靠的公開估計。

## E 層　資料中心

### E1 開發與營運

資料中心產業分兩類：一類是託管與批發業者，如 Equinix、Digital Realty、AirTrunk、GDS；另一類是雲端業者自建。北維吉尼亞的起點是 1992 年的 MAE-East 交換點，今天規模比其後五大市場加總還大（https://www.loudoun.gov/6408/Data-Centers-The-Loudoun-Story）。新聚落沿電力、土地、海纜和政策分布：
- 柔佛：DC Byte 估 2024 年容量逾 1,500MW；Knight Frank《Data Centre Atlas 2026》估已上線 IT 容量 1,110MW（https://fortune.com/asia/2025/04/17/malaysia-ai-data-centers-johor/；https://techrepublic.com/article/news-data-center-johor-apac-malaysia/）。
- 墨西哥克雷塔羅：2022 年以來約 120 億美元。
- 西班牙亞拉岡：AWS 2024 年宣布 157 億歐元（https://aboutamazon.eu/news/job-creation-and-investment/aws-plans-to-invest-15-7-billion-in-spain-supporting-the-creation-of-17-500-jobs-annually-in-local-businesses）。
- 印度維沙卡帕特南：Google 2025 年宣布 150 億美元。
- 肯亞奧卡里亞：微軟與 G42 2024 年宣布 10 億美元的地熱資料中心（https://news.microsoft.com/2024/05/22/microsoft-and-g42-announce-1-billion-comprehensive-digital-ecosystem-initiative-for-kenya/）。

地方政府常以稅收換取投資，但資料中心直接創造的就業不多。

### E2 營建與設備

資料中心是大型電力工程，需要變壓器、開關設備、不斷電系統和柴油備用發電機。Wood Mackenzie 估 2025 年美國電力變壓器短缺 30%、配電變壓器短缺 10%；2025 年第二季電力變壓器交期平均 128 週（https://www.woodmac.com/news/opinion/mind-the-gap-tackling-supply-chain-challenges-in-the-electric-td-sector/）。2026 年另有報導稱大型變壓器交期超過三年，各報導口徑不同。主要供應商名單與市佔本組未查到公開來源（見 STATUS.md 附錄 B）。柴油發電機的負擔留在當地：2024 年維吉尼亞有 177 張資料中心空污許可，勞登郡占 85 張（https://virginiamercury.com/2024/11/13/virginia-environmental-regulators-make-info-on-data-center-operations-more-publicly-accessible/）；全州備用發電機逾 13,500 台（2026，依 195 份空污許可申請統計，https://technical.ly/entrepreneurship/mapped-virginia-data-centers-thousands-of-backup-generators/）。電網業者與資料中心搶同一批設備，成本最後可能轉嫁到一般電價。

### E3 選址與在地爭議

選址看電力、土地、水、稅收優惠和網路，常落在郊區或農村，近年社區抗爭增加。
- 曼非斯：xAI 的 Colossus 2025 年被指未經許可運轉至少 35 具燃氣渦輪，2026 年 NAACP 就 Southaven 廠提告（https://techcrunch.com/2025/06/18/xai-is-facing-a-lawsuit-for-operating-over-400-mw-of-gas-turbines-without-permits；https://earthjustice.org/case/xai-illegal-gas-power-plant-data-center-colossus）。空污落在黑人社區。
- 維吉尼亞：2,100 英畝的 Prince William Digital Gateway 重劃 2025 年被判無效（https://wtop.com/prince-william-county/2025/08/judge-voids-digital-gateway-rezoning-in-prince-william-county/）。
- 亞利桑那：土桑市議會 2025 年以 7 比 0 否決 Project Blue（https://azluminaria.org/2025/08/06/tucson-city-council-rejects-project-blue-amid-intense-community-pressure/）。
- 柔佛：Gelang Patah 居民 2026 年抗議施工揚塵與用水（https://kontinentalist.com/stories/data-centres-in-johor-singapore-batam）。

衝突點包括稅收、噪音、空污、用水和電價：利益多歸企業與州政府，負擔多落在鄰近社區。

**區域補充（2026-12-17 第三輪）**：
- 巴西東北部 Pecém 的 TikTok 資料中心第一期用電 210 MW、投資估計 500 億雷亞爾，Anacé 原住民 2025 年要求暫停許可，指未獲事先諮商且鄰近水源（2025，https://www.opovo.com.br/noticias/economia/2025/10/22/entidades-pedem-suspensao-de-licenciamentos-de-data-center-do-tik-tok-no-ceara.html）。（S6-T267）
- 摩洛哥計畫在西撒哈拉 Dakhla 興建 500MW 再生能源資料中心（2025，https://www.timeslive.co.za/news/africa/2025-07-10-morocco-to-build-data-centre-powered-by-renewable-energy/），選址在占領地，遭 Western Sahara Resource Watch 反對（2025，https://wsrw.org/en/news/morocco-plans-massive-ai-center-in-occupied-western-sahara）。（S6-T285）

### E4 國家級布局

不少國家把算力當成基礎建設來規劃：
- 中國「東數西算」：2022 年 2 月正式啟動「8 大樞紐、10 大集群」，把不需低延遲的運算移往內蒙古、寧夏、甘肅、貴州等電價低的西部（https://en.people.cn/n3/2022/0220/c90000-9960400.html）。
- 阿聯：2025 年宣布 5GW 美阿 AI 園區，其中 1GW 是 Stargate UAE，首期 200MW 預計 2026 年上線（https://www.mediaoffice.abudhabi/en/technology/global-tech-alliance-launches-stargate-uae/）。
- 沙烏地：Humain 目標 2030 年 1.9GW。
- 北歐：延續 2011 年 Facebook 呂勒奧機房（S3-T141）的路線。Stargate Norway 在北極圈內的納爾維克，初期 230MW，以水力供電（https://openai.com/index/introducing-stargate-norway）。

國家級計畫以電力、土地和資本換取「主權 AI」與產業地位。海灣國家的計畫還綁定美國晶片許可與對美投資（見 G4）。

**區域補充（2026-12-17 第三輪）**：
- Microsoft 2024 年在奧克蘭啟用紐西蘭首座超大規模雲端區域，以 10 年地熱購電合約（Te Huka 3，51.4 MW）供電（2024，https://news.microsoft.com/source/asia/2024/12/11/new-zealands-first-hyperscale-cloud-is-open-for-business/）。（S6-T262）
- 阿根廷 2025 年 10 月宣布與 OpenAI、Sur Energy 在巴塔哥尼亞建最高 500 MW、250 億美元的 Stargate 資料中心，但到 2026 年 5 月仍未進入 RIGI 申請，顯示宣示與落地的落差（2026，https://batimes.com.ar/news/economy/chau-gpt-no-trace-of-mega-billion-dollar-ai-project-announced-before-elections.phtml）。（S6-T271）
- 南非成為非洲 GPU 算力的第一站：Cassava 2025 年計畫先裝 3,000 顆 Nvidia GPU，全非洲目標 12,000 顆、投資最多 7.2 億美元（2025，https://techcentral.co.za/cassava-african-ai-factory-720-million/261991/）。（S6-T295）

## F 層　能源與水

### F1 電力與電網（含用電總量估計）

用電總量有兩組主要估計，口徑不同，宜並列：
- IEA《Energy and AI》（2025）：2024 年全球資料中心用電約 415TWh（占全球 1.5%），2030 年基準情境約 945TWh；2024 年美國占 45%、中國 25%、歐洲 15%（https://www.iea.org/reports/energy-and-ai/executive-summary）。
- LBNL（2024）：美國 2023 年 176TWh（占全國 4.4%），2028 年估 325–580TWh（6.7%–12%）（https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report ；https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers ）。

小型電網先碰到上限。愛爾蘭資料中心用電占全國比例從 2015 年 5% 升到 2024 年 22%，2021 年起都柏林實質暫停新接電；2025 年 12 月新規要求新資料中心自備發電，且 80% 用電來自新增的再生能源（https://www.cru.ie/about-us/news/the-cru-publishes-its-decision-on-new-electricity-connection-policy-for-data-centres/）。新加坡 2019 年暫停新資料中心，2023 年只分配約 80MW（https://www.edb.gov.sg/en/news-and-insights/four-data-centre-proposals-selected-as-part-of-pilot-data-centre-call-for-application）。美國則回頭蓋天然氣電廠，例如路易斯安那 Entergy 為 Meta 資料中心新建三座燃氣機組，合計約 2.2GW（2025，https://lailluminator.com/2025/08/20/entergy-meta/）。長期電價風險可能轉給一般用戶。

**區域補充（2026-12-17 第三輪）**：
- 巴基斯坦 2025 年把 2,000 MW 閒置發電產能撥給比特幣挖礦與 AI 資料中心，想把電力過剩轉為外匯收入（2025，https://www.dawn.com/news/1913238）。（S6-T249）
- AEMO 2026 年預測澳洲資料中心用電由約 5 TWh（約 3%）增至 2035-36 年約 34 TWh（約 13%），集中在新南威爾斯與維多利亞（2026，https://w.media/aemo-australias-data-centres-to-use-34twh-by-2035-36/）。（S6-T258）
- 冰島以水力與地熱吸引資料中心（2022 年約占用電 6%），但電網接近滿載，國營 Landsvirkjun 2024 年 12 月把對資料中心售電降到 2022 年的三分之一（2024，https://gcn.com/geothermal-capacity-iceland-curbs-data-center/23152/）。（S6-T277）
- 衣索比亞以低價水電（約 5,200MW）吸引比特幣挖礦與資料中心：2024 年九個月售電收入逾 5 億比爾，20 多家挖礦業者取得執照（2024，https://addisfortune.news/?p=34495 ；2024，https://www.trade.gov/market-intelligence/ethiopia-energy-intensive-tech-opportunities）。（S6-T297）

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

IEA 估到 2035 年，資料中心新增用電約一半由再生能源供應，天然氣增加約 175TWh，主要在美國。年度「100% 再生能源匹配」與每小時實際用電的差距、供應鏈的隱含碳，是會計上的爭議點。企業 PPA 的實際規模未查到 2024–2025 年的公開統計（見 STATUS.md 附錄 B）。碳排的外部成本由全球分擔，綠電資源則集中流向大企業。

**區域補充（2026-12-17 第三輪）**：
- 在電力受限的南非，資料中心業者 Teraco 自建 120MW 太陽能電廠、年發電逾 354GWh，經公共電網轉供到資料中心（2024，https://www.teraco.co.za/news/teraco-commences-construction-on-120mw-utility-scale-solar-power-plant/）。（S6-T296）

### F4 用水

資料中心用水分兩類：直接用水（蒸發冷卻）和間接用水（發電）。爭議集中在乾旱地區：
- 智利 Cerrillos：Google 原揭露每日約 760 萬公升；2024 年 2 月環境法院部分撤銷許可，9 月 Google 暫停原計畫（https://datacenterdynamics.com/en/news/chile-partially-reverses-google-data-center-permit-over-water-use-concerns）。
- 烏拉圭：2023 年遇約 74 年來最嚴重乾旱，Google 計畫被迫改採氣冷（https://www.context.news/big-tech/in-latin-america-data-center-plans-fuel-water-worries）。
- 墨西哥克雷塔羅：微軟取得每年 2,500 萬公升地下水權，相當科隆市公共與都市用水配額的 24%（https://www.context.news/ai/thirsty-data-centres-spring-up-in-water-poor-mexican-town）。
- 西班牙塔拉韋拉：Meta 未公開確切用水量，估計值不一（https://www.iagua.es/noticias/redaccion-iagua/meta-ultima-en-talavera-un-centro-de-datos-de-1-000-me-que-se-abastecera-de-agua-del-tajo-por-la-red-municipal）。
- 亞利桑那：土桑否決案主因也是用水。

共同問題是業者不公開用水量。改用氣冷會增加用電，水的負擔就轉成電的負擔。

**區域補充（2026-12-17 第三輪）**：
- 阿聯資料中心用水估計從 2025 年約 240 億公升增至 2030 年約 610 億公升，但政府尚無管理計畫（2026，https://enterpriseam.com/uae/2026/11/23/water-is-one-of-the-hard-limits-on-the-uaes-ai-buildout-and-theres-no-formal-plan-yet-to-manage-it/）。（S6-T289）

## G 層　資本

### G1 雲端業者資本支出

AI 基礎建設主要靠四大雲端業者（Microsoft、Alphabet、Amazon、Meta）的資本支出推動。微軟 2025 年 1 月宣布 2025 財年將投入約 800 億美元建 AI 資料中心，過半在美國；2024 財年購置不動產與設備的現金支出為 445 億美元（不含融資租賃，https://www.microsoft.com/en-us/investor/earnings/fy-2024-q4/press-release-webcast ；含融資租賃約 557 億美元的說法待查證；2025 財年計畫見 https://www.nbcnews.com/business/business-news/microsoft-expects-spend-80-billion-ai-enabled-data-centers-12-months-rcna186176 ）。四家合計的估計如下：
- 2024 年：約 2,000 億美元（Bloomberg，https://www.bloomberg.com/news/articles/2024-11-01/tech-giants-are-set-to-spend-200-billion-this-year-chasing-ai）。
- 2025 年：3,640–4,000 億美元（Alphabet、Amazon、Apple、Meta、Microsoft 2025 會計年度預估，eMarketer 引 WSJ，https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout）。
- 2026 年：約 6,500 億美元（Bloomberg，2026 年 2 月）。

各家財年與口徑不同，數字只能看量級。這些支出向下流到 Nvidia、台積電、台灣 ODM、電力設備與營建業。資本與決策集中在少數美國企業，各國地方政府則競相提供優惠，爭取設廠。

**區域補充（2026-12-17 第三輪）**：
- 澳洲資料中心業者 AirTrunk 2024 年以逾 240 億澳元賣給 Blackstone 與 CPP，在五個亞太市場有逾 800 MW 容量，為 Blackstone 亞太最大投資（2024，https://www.financierworldwide.com/blackstone-acquires-airtrunk-in-a24bn-transaction）。（S6-T257）
- 南非是美國雲端業者在非洲的主要投資點：微軟 2025 年宣布至 2027 年再投 54 億蘭特，此前三年已投 204 億蘭特建約堡與開普敦資料中心（2025，https://news.microsoft.com/source/emea/features/microsoft-invests-zar-5-4bn-in-south-africa）。（S6-T298）

### G2 主權基金與海灣資本

海灣國家把石油收入轉投 AI：
- 阿布達比：2024 年 3 月成立 MGX，穆巴達拉與 G42 為創始夥伴（https://www.thenationalnews.com/business/technology/2024/03/11/abu-dhabi-sets-up-technology-investment-company-mgx-amid-ai-push），目標數年內資產逾 1,000 億美元（https://www.capitalbrief.com/briefing/abu-dhabi-unveils-ai-investment-firm-aims-to-surpass-us100b-aum-bdaa9571-a8f2-4773-ab87-0a13c057a452/ ）。MGX 是 2025 年 1 月 Stargate 的股權出資者之一。Stargate 計畫四年投入 5,000 億美元，首期 1,000 億，由軟銀主導財務（https://openai.com/index/announcing-the-stargate-project/）。
- 沙烏地：PIF 2025 年 5 月成立 Humain，首期採購 1.8 萬顆 GB300（https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia），並與 AMD 合作，雙方合計投資最高 100 億美元、五年內部署 500MW 算力（https://ir.amd.com/news-events/press-releases/detail/1250/amd-and-humain-form-strategic-10b-collaboration-to-advance-global-ai ）。

日本（軟銀）與海灣資本流入美國 AI 基礎建設，換取晶片、技術與在地算力園區。資金方得到地緣位置與產業轉型的機會，但也被捲入美中選邊（見 G4）。

### G3 新興 GPU 雲與融資

新興 GPU 雲（neocloud，如 CoreWeave；Crusoe 則承建 Stargate 阿比林園區）向 Nvidia 買卡、租給 AI 公司，資金大量來自私募信貸：
- CoreWeave 2024 年 5 月取得 Blackstone 領頭的 75 億美元債務融資（https://www.blackstone.com/news/press/coreweave-secures-7-5-billion-debt-financing-facility-led-by-blackstone-and-magnetar/）。前一筆債務以 GPU 作擔保。
- CoreWeave 2025 年 3 月上市，募資 15 億美元。招股書顯示微軟占 2024 年營收 62%，負債約 79 億美元（https://techcrunch.com/2025/03/05/ahead-of-a-possible-4-billion-ipo-coreweaves-founders-already-pocketed-488-million ；上市資訊 https://www.axios.com/2025/03/28/coreweave-ipo ）。

雲端業者也把資料中心移到資產負債表外：2025 年 10 月 Meta 與 Blue Owl 合資（Blue Owl 持 80%、Meta 20%），發債為約 270 億美元的 Hyperion 資料中心籌資，被稱為史上最大私募債（https://fortune.com/2025/10/31/metas-27-billion-bet-turns-ai-compute-into-wall-streets-hottest-new-investment/）。這讓建設速度加快，但若 GPU 貶值或租約不續，風險會轉給債券與信貸投資人。

**區域補充（2026-12-17 第三輪）**：
- IndiaAI Mission 透過招標向十家本地業者租用 18,693 顆 GPU（多為 NVIDIA H100），以約 40% 補貼壓低使用價格（2025，https://egov.eletsonline.com/2025/01/india-to-deploy-18693-gpus-for-ai-development-offering-up-to-47-percent-discounts/ ；https://analyticsindiamag.com/ai-news-updates/india-will-provide-the-cheapest-compute-facilities-in-the-world-at-rs67-per-gpu-hour-it-minister-ashwini-vaishnaw）。（S6-T245）

### G4 投資審查

資本流動也成了科技管制的一環：
- 美國財政部「對外投資審查」2025 年 1 月 2 日生效，禁止或要求申報美國人對中、港、澳的 AI、半導體、量子投資（https://www.clearygottlieb.com/news-and-insights/publication-listing/long-awaited-us-outbound-investment-regime-published-will-become-effective-january-2-2025）。
- 反向的外資審查由 CFIUS 負責。參院銀行委員會少數黨報告（黨派觀點）稱 CFIUS 2025 年 3 月核准 G42 投資 Cerebras（https://www.banking.senate.gov/imo/media/doc/americannationalsecurityforsalebhuaminoritystaffreport.pdf）。
- 阿聯 G42：2024 年 4 月微軟以 15 億美元入股，交易附對美阿政府的安全保證；據報 G42 移除華為設備，並已出脫中國持股（https://www.geekwire.com/2024/microsoft-invests-1-5b-in-g42-the-emirati-ai-holding-company-based-in-abu-dhabi/）。
- 晶片許可：美國商務部 2025 年 11 月 19 日准 G42 與 Humain 各購最多相當 3.5 萬顆 GB300（https://commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports）；阿聯承諾對美等額投資一事不在該聲明中，待查證。

投資審查、晶片許可和對美投資承諾綁在一起；中國資本則被排除在這個圈子之外。

## H 層 訓練資料

### H1 網路爬取
訓練資料的最大宗是公開網頁。美國加州的非營利組織 Common Crawl 從 2008 年起爬網頁，檔案庫逾 9.5 PB；GPT-3 逾 80% 的訓練 token 來自過濾後的 Common Crawl；2019–2023 年 47 個文字生成 LLM 中至少 64% 使用它（Mozilla 2024，https://www.mozillafoundation.org/documents/350/Common_Crawl_Mozilla_Foundation_2024.pdf）。掌握者是少數爬蟲營運者與雲端（AWS 免費託管）。利益流向模型公司，負擔落在網站：2023–2024 年，C4 約 5% 以上 token、最關鍵來源約 28% 以上已被 robots.txt 完全禁止（https://arxiv.org/abs/2407.14933）。網路基礎設施業者開始收費：處理約 20% 網路流量的 Cloudflare 2025 年 7 月預設封鎖 AI 爬蟲並推出 Pay Per Crawl（https://www.niemanlab.org/2025/07/cloudflare-will-block-ai-scraping-by-default-and-launches-new-pay-per-crawl-marketplace/）。本組蒐集時（2026-12）就遇到 The Register 轉址到 TollBit 收費閘道、twobirds.com 回應 HTTP 402，可見收費爬取已經普及。

### H2 內容授權交易
網頁被封鎖後，AI 公司改向大型內容擁有者付費。主要買方是 OpenAI、Google、Microsoft、Meta；賣方是新聞集團、平台、圖庫與學術出版社，集中在美英。已知金額多為報導估計：News Corp 五年逾 2.5 億美元（WSJ 估，2024，https://www.engadget.com/openai-will-reportedly-pay-250-million-to-put-news-corps-journalism-in-chatgpt-214615249.html）；Reddit–Google 約 6,000 萬美元（2024，https://www.cbsnews.com/news/google-reddit-60-million-deal-ai-training）；Shutterstock 2023 年 AI 授權營收 1.04 億美元、估 2027 年最高 2.5 億美元（https://www.aol.com/shutterstock-earned-over-100-million-170917396.html）；Taylor & Francis 與 Microsoft 首年逾 1,000 萬美元（2024，https://timeshighereducation.com/news/academic-backlash-publisher-lets-microsoft-train-ai-papers）、Wiley 4,400 萬美元（2024，https://thebookseller.com/news/wiley-set-to-earn-44m-from-ai-rights-deals-confirms-no-opt-out-for-authors）。錢流向擁有版權或平台的公司；實際寫作的記者、研究者、論壇志願者多半無法退出、也沒有額外報酬。

### H3 書籍
書被視為最高品質的長文本。來源有三條：一是影子圖書館（LibGen、Z-Library、Anna's Archive、Books3），Books3 約 19.6 萬本（2023，https://gizmodo.com/anti-piracy-group-takes-ai-training-dataset-books3-off-1850743763）；二是收購實體書拆裝掃描，Anthropic 2024 年起向美國 Better World Books、英國 World of Books 等二手書商成批購書，廠商文件提到半年處理 50 萬至 200 萬本（Euronews 2026，https://euronews.com/culture/2026/08/05/project-panama-how-anthropic-secretly-destroyed-millions-of-books-to-train-its-ai），2026 年更出現 ISBNdb 等匿名仲介替 AI 實驗室收購「2022 年前、無 AI 汙染」的舊書（https://thenextweb.com/news/ai-companies-buying-old-books-training-data-slop）；三是出版社授權，HarperCollins 每本 5,000 美元、作者分一半（2024，https://www.publishersweekly.com/pw/print/20241125/96533-agents-authors-question-harpercollins-ai-deal.html）。盜版路線的代價是 Anthropic 15 億美元和解、約每本 3,000 美元（2026，https://firstamendment.mtsu.edu/post/judge-approves-1-5b-anthropic-settlement-over-pirated-books-used-to-train-chatbot/）。前史是 Google 圖書掃描與 2015 年合理使用判決。二手書因此從清倉品變成跨國流動的原料，紙本在掃描後被回收。

### H4 影音
影片、字幕與聲音是多模態模型的原料。YouTube（Google）擁有最大影片庫，但外部公司也曾透過 EleutherAI 的資料集使用 173,536 支影片的字幕（2024，https://www.proofnews.org/apple-nvidia-anthropic-used-thousands-of-swiped-youtube-videos-to-train-ai/）。之後形成按分鐘計價的授權市場：未公開素材每分鐘 1–4 美元，Troveo 等中介已付創作者逾 500 萬美元（2025，https://www.thestar.com.my/tech/tech-news/2025/01/13/youtubers-are-selling-their-unused-video-footage-to-ai-companies）。聲音與表演方面，美國 SAG-AFTRA 電玩配音員為 AI 保障罷工近一年，2025 年 7 月批准新約（https://www.pcgamer.com/gaming-industry/the-videogame-voice-actors-strike-officially-ends-as-performers-ratify-agreement-between-sag-aftra-and-publishers）。創作者與演員是否被告知、能否拿到錢，取決於所在國有無強勢工會或法律。

### H5 使用者資料
擁有數十億用戶的平台（Meta、X、LinkedIn、Google）可以改條款，把用戶貼文直接變成訓練資料。差異在法制：美國多採「預設納入、可退出」，例如 LinkedIn 2024 年先訓練後改條款（https://techcrunch.com/2024/09/18/linkedin-scraped-user-data-for-training-before-updating-its-terms-of-service）；歐盟依 GDPR，由愛爾蘭資料保護委員會（DPC）擔任主要監理，2024 年 6 月迫使 Meta 暫停（Meta 已寄出逾 20 億則通知，https://techcrunch.com/2024/06/14/meta-pauses-plans-to-train-ai-using-european-users-data-bowing-to-regulatory-pressure）、2025 年 4 月再以可反對的方式恢復（https://techcrunch.com/2025/04/14/meta-to-start-training-its-ai-models-on-public-content-in-the-eu），並對 X 訓練 Grok 提起法院程序（2024，https://www.dataprotection.ie/news-media/press-releases/data-protection-commission-welcomes-conclusion-proceedings-relating-xs-ai-tool-grok）。負擔落在要自己找退出表單的使用者，歐洲以外的用戶保障更少。

**區域補充（2026-12-17 第三輪）**：
- 印度 2025 年 11 月公告 DPDP 規則，給 18 個月遵循期，違反安全義務最高罰 250 crore 盧比，界定使用者資料在印度的使用條件（2025，https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf）。（S6-T254）
- 巴西 ANPD 2024 年 7 月暫停 Meta 以巴西用戶公開貼文訓練 AI，違者每日罰 5 萬雷亞爾，是南方國家以個資法管住訓練資料來源的案例（2024，https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-determina-suspensao-cautelar-do-tratamento-de-dados-pessoais-para-treinamento-da-ia-da-meta）。（S6-T269）

### H6 資料經紀與資料集市集
介於內容擁有者與模型公司之間的中介層：資料授權新創、資料集平台、標註兼資料供應商。市場規模估計 2024 年約 32 億美元，Google、NVIDIA、Microsoft、IBM、AWS、CloudFactory、Lionbridge 七家合占約 31%（GMI 2025，https://www.gminsights.com/industry-analysis/ai-training-dataset-market；其他機構定義不同，數字差距大）。新創被基礎設施巨頭整併：Cloudflare 2026 年 1 月收購英國資料市集 Human Native（https://www.cloudflare.com/press/press-releases/2026/cloudflare-strengthens-content-offering-to-ai-companies-with-acquisition-of-human-native/）。開放端則以 Hugging Face 為中心，2026 年 12 月列有約 118.8 萬個資料集（https://huggingface.co/datasets），FineWeb 提供約 15 兆 token 的清理網頁資料（2024，https://arxiv.org/abs/2406.17557），但以英文為主。

### H7 在地語言與主權語料
主流模型以英文為主，許多國家與社群自建語料與模型。非洲有草根社群 Masakhane（30 國逾千人，https://www.masakhane.io/）與南非 Lelapa AI，後者的 InkubaLM 只有 19 億 token 的五種非洲語言資料（2024，https://huggingface.co/lelapa/InkubaLM-0.4B）。國家主導的有印度 Bhashini（22 種官方語言，AI4Bharat 負責資料，2022，https://indicnlp.ai4bharat.org/static/documents/DMU_Data_Report_May_2022.pdf）、新加坡 SEA-LION（東南亞語料約 13%、英文約 63%，2024，https://www.context.news/ai/singapore-builds-ai-model-to-represent-southeast-asians）、阿聯 Jais（3,950 億 token 中阿拉伯語 1,160 億，並用機器翻譯補足，2023，https://www.cerebras.ai/press-release/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception ；機器翻譯見技術報告 https://arxiv.org/abs/2308.16149 ）、台灣 TAIDE（瓶頸是取得可商用授權的中文資料，2024，https://technews.tw/2024/04/30/tw-ai-llm-taide/）、挪威國家圖書館（以法定送存館藏訓練，並研究作者補償，https://arxiv.org/abs/2412.09460）。多數仍以美國的 Llama、Gemma 或 Qwen 等基礎模型再訓練；語料選擇也牽涉官方史觀。

**區域補充（2026-12-17 第三輪）**：
- 毛利社群媒體 Te Hiku Media 以 Kaitiakitanga 授權自管毛利語語音資料，而 OpenAI Whisper 的訓練資料含 1,381 小時毛利語（2023，https://www.rnz.co.nz/news/national/487275/indigenous-groups-in-nz-us-fear-colonisation-as-ai-learns-languages）。（S6-T261）
- 卡達 QCRI 的 Fanar 用約 1 兆 token 訓練，其中 4,100 億為自行蒐集的阿拉伯語語料，涵蓋海灣、黎凡特、埃及方言（2025，https://huggingface.co/QCRI/Fanar-1-9B）。（S6-T288）
- 奈及利亞以國家計畫建在地語言語料：N-ATLaS 2025 年以 Llama-3 8B 微調、約 3.92 億 token 涵蓋豪薩、伊博、約魯巴語（2025，https://huggingface.co/NCAIR1/N-ATLaS）。（S6-T299）
- 西非語言靠電信業者補語料：Orange 2024 年宣布為沃洛夫語（約 1,600 萬人）與普拉爾語做模型（2024，https://newsroom.orange.com/orange-to-expand-open-source-ai-models-to-african-regional-languages-for-digital-inclusion?lang=eng ），2026 年發布的沃洛夫語模型改用 Qwen3 並以機器翻譯資料訓練（2026，https://thenextweb.com/news/orange-wolof-ai-models-qwen3-hugging-face）。（S6-T300）

### H8 合成資料與蒸餾
人類資料不夠或受限時，業者改用模型生成資料或「蒸餾」別家模型的輸出。工具端有 Nvidia 2025 年以九位數美元收購的 Gretel（https://siliconangle.com/2025/03/19/nvidia-reportedly-acquires-gretel-320m-strengthen-ai-training-tools/）。蒸餾成為中美爭議：2025 年 1 月 Microsoft、OpenAI 調查 DeepSeek 是否透過 API 大量擷取輸出（https://techcrunch.com/2025/01/29/microsoft-probing-whether-deepseek-improperly-used-openais-api/）；2026 年 2 月 Anthropic 稱三家中國實驗室以約 24,000 個帳號進行逾 1,600 萬次互動（單方說法，https://anthropic.com/news/detecting-and-preventing-distillation-attacks）。風險是「模型崩潰」：以 AI 生成資料遞迴訓練會讓分布尾端消失（Nature 2024，https://oatml.cs.ox.ac.uk/publications/202407_Shumailov_ModelCollapse.html），因此反而推高人類資料與舊書的價值。

### H9 評測基準產業
評測基準決定「誰的模型比較好」，已從學術資料集變成有資金、有利益衝突的產業。前史是 ImageNet：李飛飛團隊透過 Amazon Mechanical Turk 以群眾外包標註，2009 年發表（Quartz 2017，https://web.archive.org/web/20231230074521/https://qz.com/1034972/the-data-that-changed-the-direction-of-ai-research-and-possibly-the-world ），資料集目前收錄 14,197,122 張圖、21,841 個類別（image-net.org，https://web.archive.org/web/20261026215639/https://www.image-net.org/about.php ）。現在的評測由模型公司出資或與之合作：FrontierMath 的 300 題由 OpenAI 委託並擁有，另留 50 題保留集（2025，https://epoch.ai/blog/openai-and-frontiermath）；美國柏克萊出身的 LMArena 以群眾投票排名，2025 年 4 月 Meta 以未公開的實驗版取得高分引發爭議（https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark）。出題的數學家、投票的使用者多半無報酬，排名利益歸模型公司。

### H10 著作權訴訟與法制
各國對「拿作品訓練」的法律答案不同，決定了資料在哪裡被取用。美國靠合理使用個案判決：2025 年 Bartz 案認定訓練與掃描購入書籍屬合理使用、盜版不算（https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf），Kadrey 案 Meta 因原告舉證不足勝訴；紐約時報案 2025 年 3 月獲准繼續（https://www.cbsnews.com/news/lawsuit-against-openai-newspaper-copyright）。英國 Getty 案 2025 年 11 月認定模型本身不是侵權複製物（https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf）。日本第 30 條之 4 原則允許「非享受目的」利用（文化廳 2024，https://www.bunka.go.jp/english/policy/copyright/pdf/94055801_01.pdf）；歐盟 2019 年指令允許資料探勘但權利人可退出。印度 ANI 案在德里高等法院審理中（https://cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/ani-media-pvt-ltd-v.-openai-opco-llc）；中國以奧特曼案確立生成服務商的注意義務（https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/ultraman-ai-case-china-defining-copyright-liability-generative-ai-providers-2025-02-18_en）。法制寬鬆地成為訓練地，權利人要跨國才能求償。

**區域補充（2026-12-17 第三輪）**：
- 澳洲 2025 年 10 月排除 AI 訓練的文字與資料探勘例外，訓練資料改走授權路線（2025，https://www.itnews.com.au/news/government-rules-out-ai-training-exemption-in-copyright-laws-621309）。（S6-T260）

## I 層 勞動與人才

### I1 資料標註平台
模型需要人替資料加標籤、評分、修正。平台公司集中在美國（Scale AI 與其 Remotasks、Outlier）、澳洲（Appen）等，工作者分布在肯亞、菲律賓、委內瑞拉、印度等地。2018 年中估計約 20 萬委內瑞拉人註冊 Hive Micro 與 Spare5 兩個標註平台，Scale（Remotasks 母公司）稱委國工作者時薪平均略高於 0.9 美元（記者自己試做兩小時只賺 0.11 美元）（https://www.technologyreview.com/2022/04/20/1050392/ai-industry-appen-scale-data-labels/）。價值集中在平台：Meta 2025 年以 143 億美元買下 Scale 49% 無表決權股份（https://www.deeplearning.ai/the-batch/meta-invests-14-3-billion-in-scale-ai-hires-ceo-alexandr-wang ），估值逾 290 億美元（https://scale.com/blog/scale-ai-announces-next-phase-of-company-evolution），平台卻可隨時撤出，例如 2024 年 3 月 Remotasks 停止在肯亞運作（https://citizen.digital/tech/users-unable-to-access-popular-online-gig-site-remotasks-amid-reports-of-kenya-closure-n338360）。中國走國家主導路線：標註市場約 50.8 億元人民幣、近 200 萬名標註員（專家估計，Sixth Tone 2023，https://www.sixthtone.com/news/1014142/across-china%2C-an-unseen-rural-workforce-is-shaping-the-future-of-ai），2025 年發改委目標年複合成長逾 20% 並建標註基地（https://cset.georgetown.edu/publication/china-ndrc-data-labeling-opinions/），貴州目標 2026 年約 2 萬人（https://regional.chinadaily.com.cn/wic/2025-11/16/c_1142977.htm）。

**區域補充（2026-12-17 第三輪）**：
- Karya 付印度農村工作者約每小時 5 美元製作在地語言語音資料，轉售時另付權利金，至 2024 年已有逾 3 萬人參與（2024，https://news.microsoft.com/source/asia/features/village-by-village-creating-the-building-blocks-for-ai-tools-with-work-that-also-educates/）。（S6-T248）
- 阿根廷、巴西、委內瑞拉共 911 名 AI 資料工作者的調查顯示，這些高學歷勞工普遍處於低薪與非正式狀態，南美是資料標註外包的重要供給地（2025，https://www.arxiv.org/abs/2502.06317）。（S6-T275）
- 黎巴嫩的敘利亞難民透過 Humans in the Loop 做遠端資料標註，2021 年一期訓練 25 人以上、僱用 20 多人（2021，https://techfugees.com/all_news/techfugees-lebanon-and-humans-in-the-loop-are-providing-remote-work-opportunities-in-lebanon/）。（S6-T284）
- 烏干達古盧是 Sama 的標註中心之一：Fairwork 2025 年評估時烏干達約 300 人、肯亞逾 3,000 人，Sama 評分由 5/10 降為 3/10（2025，https://fairwork.oii.ox.ac.uk/wp-content/uploads/sites/17/2025/12/Fairwork-Report-Sama_2025.pdf）。（S6-T302）

### I2 RLHF 與專家標註
大型語言模型的「人類回饋強化學習」與推理資料，需要醫師、律師、程式設計師、博士生等專家，形成高學歷的零工市場，主要在美國，也招募全球英語人才。Mercor 名冊逾 3 萬名專家、平均時薪逾 85 美元，2025 年 10 月估值 100 億美元（https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/）；Surge AI 據 Bloomberg 2024 年營收約 12 億美元，2025 年估值報導介於 150 億至 250 億美元以上（https://dealroom.co/charts/surge-ai-deep-dive）。與 I1 相比工資高很多，但同樣是按時或按件計酬的承包者，沒有長期雇用保障；平台抽取媒合費（Mercor 按小時收取仲介與媒合費，同上 TechCrunch）。

### I3 內容審核與紅隊
在模型上線前替它看最有害的內容（暴力、性虐待、仇恨），以訓練過濾器；也包括外包的社群內容審核。主要外包商有 Sama（美國／肯亞）、Teleperformance（法國）、Majorel，工作地在肯亞、哥倫比亞、菲律賓等。OpenAI 付 Sama 每小時 12.5 美元，肯亞員工實領約 1.32–2 美元（2021–22，TIME 2023，https://time.com/6247678/openai-chatgpt-kenya-workers/）；哥倫比亞 TikTok 審核員日薪低至 10 美元，Teleperformance 在哥國雇用逾 4.2 萬人（2022，https://time.com/6231625/tiktok-teleperformance-colombia-investigation）。「AI 安全」的心理健康成本由南方外包勞工承擔。

**區域補充（2026-12-17 第三輪）**：
- 摩洛哥是 TikTok 中東北非內容審核的外包地：約 1,400 名 Majorel 員工以約 2 美元時薪審核阿拉伯語內容（2022，https://fr.le360.ma/societe/suicides-pedopornographie-violences-lenfer-psychologique-des-moderateurs-de-contenus-marocains-de-264644/）。（S6-T283）
- 迦納接手肯亞之後的內容審核外包：阿克拉約 150 名 Majorel 審核員基本月薪約 1,300 塞地，2025 年準備起訴（2025，https://www.graphic.com.gh/tech-news/facebook-facing-lawsuits-in-ghana-over-impact-of-extreme-content-on-moderators.html）。（S6-T301）

### I4 勞工組織與訴訟
資料勞動者開始組織與發聲。2023 年 5 月 1 日，逾 150 名為 Facebook、TikTok、ChatGPT 工作的外包工作者在奈洛比成立非洲內容審核員工會（https://time.com/6275995/chatgpt-facebook-african-workers-union/）；哥倫比亞 Teleperformance 2023 年簽約保障組工會權。研究與評比工具也在發展：牛津 Fairwork 2023 年評比 15 個雲端工作平台，Scale／Remotasks 只得 1 分、Appen 3 分（滿分 10）（https://www.oii.ox.ac.uk/new-oxford-report-sheds-light-on-labour-malpractices-in-the-remote-work-and-ai-booms/）；DAIR 與 Weizenbaum 研究所的 Data Workers' Inquiry 讓九國五大洲的工作者自己做研究（https://data-workers.org/）。肯亞也有審核員控告 Meta 與 Sama 的訴訟（見 S3-T160）。

**區域補充（2026-12-17 第三輪）**：
- 孟加拉是全球第二大線上接案勞動供給國，2024 年斷網約五天造成業界估計至少 3 億美元損失，接案者失去客戶與平台排名（2024，https://restofworld.org/2024/bangladesh-internet-blackout-tech-industry/）。（S6-T250）

### I5 硬體鏈勞工
AI 的實體基礎（晶片、伺服器、手機）同樣依賴底層勞動：上游的礦工、中游的組裝廠工人與移工。富士康鄭州廠所在工業區雇用約 20 萬人，2022 年 11 月工人因獎金跳票與封閉管理抗議遭毆打（https://www.pbs.org/newshour/world/workers-beaten-detained-after-zero-covid-protests-at-chinese-iphone-factory）。上游方面，剛果民主共和國 2024 年 12 月在法國、比利時對 Apple 子公司提刑事告訴，指其供應鏈含東剛果衝突區的錫、鉭、鎢、金（https://www.aljazeera.com/2024/12/20/why-has-drc-filed-criminal-charges-against-apple-over-conflict-minerals）；手工鈷礦與童工見 S1-T054。AI 伺服器組裝與晶圓廠勞工的專門資料本組未能蒐集（見 STATUS.md 附錄 B）。

### I6 研究人才流動
頂尖研究人才是最稀缺的「投入」，各國以簽證與人才計畫爭奪。美國仍是主要磁吸地：卡內基追蹤 100 名 2019 年在美發表 NeurIPS 論文的中國籍研究者，2025 年 87 人仍在美、10 人到中國（https://carnegieendowment.org/emissary/2025/12/china-ai-researchers-us-talent-pool）。但美國 2025 年 9 月要求 H-1B 新申請附 10 萬美元（https://www.whitehouse.gov/presidential-actions/2025/09/restriction-on-entry-of-certain-nonimmigrant-workers/），中國同年 10 月推出不需雇主邀請的 K 字簽證吸引外國青年科技人才（https://english.beijing.gov.cn/latest/news/202508/t20250815_4173534.html）。人才培養成本多由來源國（中國、印度等）負擔，研究成果的價值多留在美國企業。

## J 模型、雲端與應用

### J1 雲端平台
雲端平台把資料中心的算力切成小塊出租，是多數模型訓練和推論實際運作的地方。市場高度集中：Synergy Research 2025 年第三季數據顯示全球雲端基礎設施營收約 1,070 億美元，AWS 占 29%、Microsoft 20%、Google 13%，三家合計 63%；中國的阿里雲 4%、Oracle 3%，其他「新雲端」（neocloud）多半不到 1%（https://www.techtarget.com/searchcloudcomputing/news/366634757/The-big-three-grab-two-thirds-of-107B-cloud-market-in-Q3）。雲端業者也透過投資綁定模型公司，例如微軟 2023 年擴大投資 OpenAI，Azure 成為 OpenAI 的獨家雲端（https://blogs.microsoft.com/blog/2023/01/23/microsoftandopenaiextendpartnership/）。利益集中在美國三家雲端，以及能用低價取得算力的大客戶。其他國家多半向美國業者租用算力，或者像沙烏地、印度一樣由政府補貼自建（見 J5）。華為雲在本組沒有找到可核對的市佔數字。

**區域補充（2026-12-17 第三輪）**：
- Google 與 Amazon 承接以色列政府 12 億美元的 Nimbus 雲端合約，2024 年 Google 解僱 28 名抗議員工（2024，https://www.opb.org/article/2024/04/19/google-workers-protest-gaza-war/）。（S6-T282）

### J2 基礎模型公司
基礎模型公司負責訓練大型語言模型和多模態模型。美國有 OpenAI、Anthropic、Google 等閉源業者，Meta 則走開放權重路線。中國業者在 2025 年快速追上：DeepSeek R1 在 2025 年 1 月以 MIT 授權公開，1 月 27 日輝達市值單日蒸發近 6,000 億美元（https://techcrunch.com/2025/01/27/nvidia-drops-600bn-off-its-market-cap-amid-the-rise-of-deepseek）。月之暗面在 2025 年 7 月公開 1 兆參數的 Kimi K2（https://huggingface.co/moonshotai/Kimi-K2-Instruct）。歐洲以法國 Mistral 為主，2025 年 9 月募得 17 億歐元，由 ASML 領投，估值 117 億歐元（https://mistral.ai/fr/news/mistral-ai-raises-1-7-b-to-accelerate-technological-progress-with-ai）。波灣國家則由政府研究院自研，例如阿聯 TII 在 2023 年開源 Falcon 40B。韓國 Naver 在 2021 年推出 HyperCLOVA，訓練資料約 97% 是韓語，2023 年再推出 HyperCLOVA X。訓練成本主要落在少數有資本和算力的企業與國家；拉美、非洲幾乎沒有自研的前沿模型。

### J3 開放權重與模型平台
開放權重是指公開模型參數，讓任何人都能下載、微調和部署。Meta 在 2023 年 7 月釋出可商用的 Llama 2，微軟、AWS、Hugging Face 都提供下載（https://about.fb.com/news/2023/07/llama-2/）。模型主要經由 Hugging Face 擴散：2025 年平台上的公開模型超過 200 萬個，過去一年中國模型占下載量 41%，已超過美國（https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）。阿里巴巴的 Qwen 在 Hugging Face 上有 151,448 個衍生模型，2026 年下載約 20 億次；阿里巴巴自報的累計下載超過 30 億次、衍生模型超過 30 萬個，兩者計算口徑不同（https://thenextweb.com/news/alibaba-qwen-downloads-hugging-face-open-models）。開放權重降低了小國和新創的門檻，台灣 TAIDE、東南亞 SEA-LION 都以 Llama、Gemma 為底層模型。不過底層模型仍由美中大企業決定，平台本身也集中在一家公司手上。

### J4 應用層：API、推論、企業導入與顧問
應用層把模型做成產品，賣給個人和企業，常見形式有 API、聊天介面、程式助理和 AI 代理。2022 年 11 月 30 日 ChatGPT 上線，開啟了消費端市場（https://openai.com/index/chatgpt/）。企業導入 AI 常需要顧問與系統整合商：Accenture 2025 會計年度的生成式 AI 新訂單達 59 億美元，約占總新訂單 806 億美元的 7%（https://www.sec.gov/Archives/edgar/data/1467373/000146737325000213/q4fy25earnings8-kexhibit.htm）。推論價格快速下降：GPT-3.5 等級模型的推論成本，在 2022 年 11 月到 2024 年 10 月間降了 280 倍以上（https://hai.stanford.edu/ai-index/2025-ai-index-report）。價值分散在模型公司、雲端業者和顧問業者之間。客服、翻譯等外包勞動受到的衝擊則見 K3。

### J5 主權 AI
「主權 AI」是指國家出資建置本國的算力、資料和模型，以減少對美中的依賴。印度在 2024 年 3 月通過 IndiaAI Mission，五年預算 10,372 crore 盧比，目標部署 1 萬顆以上 GPU（https://inc42.com/buzz/cabinet-approves-indiaai-mission-allocates-inr-10372-cr-to-spur-ai-innovation）。沙烏地公共投資基金在 2025 年 5 月成立 HUMAIN，計畫五年內以數十萬顆輝達 GPU 建置最高 500 MW 的算力（https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia）。歐盟到 2025 年 10 月已選出 19 座 AI 工廠，InvestAI 另規劃 200 億歐元建 AI 超級工廠（https://commission.europa.eu/topics/competitiveness/competitiveness-coordination-tool-projects/ai-gigafactories_en）。日本 2024 年起推動 GENIAC，台灣國科會則在 2024 年釋出 TAIDE-LX-7B（https://taipeitimes.com/News/taiwan/archives/2024/05/04/2003817360）。這些計畫的錢多半流向美國晶片商，本地模型也常建立在美國的開放權重上。法國的國家級主權 AI 計畫本組沒有查到可核對的資料，只收了 Mistral。

**區域補充（2026-12-17 第三輪）**：
- 智利 CENIA 2026 年發布的 Latam-GPT 以 Llama 3.1 為底、700 億參數，蒐集 20 個拉美國家與西班牙的 260 萬份文件，總經費約 55 萬美元，是區域主權 AI 的低成本路線（2026，https://techpolicy.press/latamgpt-navigates-the-gap-between-regional-aspiration-and-market-realities）。（S6-T272）

### J6 內容管制：中國生成式 AI 管理與備案
中國對生成式 AI 採取上線前審查。2023 年 8 月 15 日施行的《生成式人工智能服務管理暫行辦法》由網信辦等七個部門發布，要求具「輿論屬性或社會動員能力」的服務辦理備案並通過安全評估（https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm）。截至 2024 年底，共有 302 款生成式 AI 服務完成國家備案（其中 2024 年新增 238 款），另有 105 款應用在地方登記（https://www.cac.gov.cn/2025-01/08/c_1738034725920930.htm）。2025 年 9 月起又要求 AI 生成內容加上標識（見 M4）。結果是中國形成一個和境外隔開、由國內平台主導的模型市場，合規成本由業者負擔，內容邊界由國家決定。

**區域補充（2026-12-17 第三輪）**：
- 斯里蘭卡 2024 年通過《網路安全法》，由五人委員會認定非法內容並要求外國平台負責，科技業聯盟以撤資風險反對（2024，https://www.aljazeera.com/news/2024/1/24/sri-lanka-parliament-passes-bill-to-regulate-online-content）。（S6-T251）

## K 消費與社會

### K1 使用與普及
生成式 AI 普及得很快，但分布不均。ChatGPT 在 2025 年 10 月自報每週有 8 億用戶（https://techcrunch.com/2025/10/06/sam-altman-says-chatgpt-has-hit-800m-weekly-active-users/）。中國市場相對封閉，字節跳動的豆包在 2025 年 12 月日活躍用戶破 1 億（https://kr-asia.com/doubao-hits-100-million-daus-as-bytedance-extends-its-ai-lead）。微軟的 AI 擴散報告指出，2025 年下半年全球約六分之一人口使用生成式 AI；工作年齡人口的使用率，全球北方是 24.7%，全球南方是 14.1%，差距還在擴大。阿聯以 64.0% 居首（https://blogs.microsoft.com/on-the-issues/2026/01/08/global-ai-adoption-in-2025/）。Anthropic 2025 年 9 月以 Claude 使用量計算：以色列是依人口預期值的 7 倍，印度只有 0.27、奈及利亞 0.2（https://www.anthropic.com/research/anthropic-economic-index-september-2025-report）。史丹佛 AI Index 統計，2024 年有 78% 的組織使用 AI。三份資料的口徑不同，可以並列比較。

**區域補充（2026-12-17 第三輪）**：
- 尼泊爾 2025 年封鎖 26 個未在當地登記的外國平台，引發至少 19 人死亡的 Z 世代抗議後撤銷（2025，https://techcrunch.com/2025/09/08/nepal-reverses-social-media-ban-as-protests-turn-deadly）。（S6-T252）
- 安圭拉的 .ai 網域因 AI 熱潮在 2023 年帶來約 3,200 萬美元、占政府收入兩成以上，2026 年前七個月更達 2.17 億東加勒比元，是加勒比小島意外分到的 AI 租金（2024，https://www.imf.org/en/news/articles/2024/05/15/cf-an-ai-powered-boost-to-anguillas-revenues）。（S6-T274）

### K2 裝置：AI 手機、AI PC 與邊緣晶片
裝置端的 AI 把部分推論從雲端移到手機和電腦，主要靠晶片裡的 NPU（神經處理單元）。微軟在 2024 年 5 月推出 Copilot+ PC，規定 NPU 至少 40 TOPS，首批全部採用高通 Snapdragon X（45 TOPS）（https://www.qualcomm.com/news/releases/2024/05/snapdragon-x-series-is-the-exclusive-platform-to-power-the-next-）。台灣聯發科在 2024 年 5 月推出天璣 9300+，宣稱手機上可以跑 70 億參數模型，支援 Llama、Gemini Nano、通義千問、文心等模型（廠商數據）（https://www.mediatek.com/press-room/mediatek-boosts-flagship-smartphone-performance-with-dimensity-9300-soc）。Counterpoint 預估 2025 年生成式 AI 手機出貨超過 4 億支，約占全部的三分之一，主要由蘋果、三星主導（https://www.counterpointresearch.com/en/insights/genai-smartphone-shipments-to-exceed-400-million-in-2025-capturing-onethird-of-global-market）。利益落在晶片設計商（高通、聯發科、蘋果）和品牌商；換機潮也會加速電子廢棄物增加（見 L3）。

### K3 受衝擊的產業：客服、翻譯、插畫、教育
最先受衝擊的是可以遠距外包、以文字或圖像為產出的工作。菲律賓的 BPO（商業流程外包）約有 170 萬人，2023 年營收 355 億美元，約七成需求來自北美。IMF 2025 年將客服、電話行銷列為「高暴露、低互補」，也就是容易被取代的工作（https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025043-print-pdf.pdf.md）。不過產業協會自報 2025 年就業仍成長 4%，達 168 萬人（https://www.philstar.com/metro/2026/06/13/2534925/philippines-bpo-sector-grows-4-168m-despite-ai-fears），兩種說法可以並列。Duolingo 在 2023 年底裁減約 10% 約聘人員，部分原因是改用 AI 翻譯。中國遊戲插畫職缺據獵頭估計一年減少約七成（https://restofworld.org/2023/ai-image-china-video-game-layoffs/）。教育內容業者 Chegg 在 2025 年裁員約 45%。成本下降的好處由發包企業取得，風險則落在全球南方的外包勞工和接案者身上。印度 BPO 本組沒有找到可核對的資料。

**區域補充（2026-12-17 第三輪）**：
- 印度最大 IT 服務商 TCS 2025 年宣布裁員約 12,200 人（約 2% 人力），以人力計價的外包模式受 AI 與客戶壓價衝擊（2025，https://gulfnews.com/business/markets/indias-tata-consultancy-services-to-cut-12000-jobs-1.500212931）。（S6-T247）

### K4 內容與廣告：搜尋流量轉移與新聞業
搜尋引擎直接給出 AI 摘要以後，使用者點進原始網站的比例下降，內容網站的流量和廣告收入因此受到威脅。Pew 追蹤 2025 年 3 月的 68,879 次 Google 搜尋：出現 AI 摘要時，點擊一般連結的比例只有 8%，沒有摘要時是 15%，點擊摘要內連結的只有 1%（https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/）。Google 認為這項研究的方法有問題。Chegg 在 2025 年 2 月控告 Google，指 AI 摘要擷取它的內容、讓它失去導流（https://www.fortune.com/2025/02/26/chegg-google-ai-lawsuit）。利益從內容生產者移向搜尋與模型平台。新聞業和 AI 公司的授權協議屬第 3 組的範圍，這裡不重複。

### K5 落差與語言
使用 AI 的前提是能上網。ITU 估計 2025 年全球仍有 22 億人離線，其中 96% 在中低所得國家；高所得國家的上網率是 94%，低所得國家只有 23%（https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-Facts-and-Figures.aspx）。語言是另一道門檻，因為主流模型以英語資料為主。一些地區開始自建模型：AI Singapore 的 SEA-LION 涵蓋 11 種東南亞語言，以 MIT 授權開放（https://arxiv.org/abs/2504.05747）；南非 Lelapa AI 在 2024 年推出約 4 億參數的 InkubaLM，支援祖魯語、約魯巴語、史瓦希里語、科薩語、豪薩語，訓練算力由微軟贊助（https://huggingface.co/lelapa/InkubaLM-0.4B）。這些區域模型多半仍建立在美國的開放權重或捐贈的算力上。拉美的 Latam-GPT 由智利國家人工智慧中心（CENIA）主導，2026 年 2 月發表，以 Meta 的 Llama 3.1 架構為基礎、約 700 億參數，主要以西班牙語和葡萄牙語訓練，首版在 Amazon Web Services 上開發，經費約 55 萬美元、主要來自拉丁美洲開發銀行（CAF）（Dawn 2026，https://www.dawn.com/news/1972511 ；Intellinews 2026，https://www.intellinews.com/chile-launches-latam-gpt-in-push-for-regional-ai-sovereignty-425563/ ）。

**區域補充（2026-12-17 第三輪）**：
- 撒哈拉以南非洲在使用端被裝置與資費擋在外面：2024 年只有 25% 人口使用行動網路，最窮 20% 買入門手機要花月所得 87%（2025，https://www.gsma.com/somic/wp-content/uploads/2025/09/The-State-of-Mobile-Internet-Connectivity-2025-Overview-Report.pdf）。（S6-T306）

## L 汰換、回收與廢棄

### L1 汰換與二手市場
AI 加速器更新很快，讓伺服器的汰換週期跟著縮短。Amazon 自 2025 年 1 月起，把部分伺服器和網路設備的使用年限從 6 年縮為 5 年，預估減少 2025 年營業利益約 7 億美元，並提前汰除部分設備（https://deepquarry.substack.com/p/amazon-revises-server-lifespan-amid）。另一方面，出口管制讓舊晶片在灰色市場裡延長壽命。路透 2025 年 7 月報導，中國約有十多家業者專門維修被禁運的 H100、A100，其中一家每月最多修 500 顆（https://www.bnnbloomberg.ca/business/2025/07/25/in-china-repair-demand-for-banned-nvidia-ai-chipsets-booms/）。雲端業者把汰換的成本攤進折舊；舊晶片則流向被管制、買不到新晶片的市場。

### L2 資產處置產業（ITAD）
ITAD（IT 資產處置）業者負責資料中心設備的資料抹除、拆解、翻新轉售和送交回收。Iron Mountain 在 2022 年初以 7.25 億美元取得 ITRenew 八成股權。ITRenew 向超大規模雲端業者收購汰役伺服器，翻新後以約半價轉售，年營收超過 4.15 億美元（https://www.networkworld.com/article/3645490/iron-mountain-acquires-itrenew-in-sustainability-move.html）。雲端業者也把這項工作收回自己做：微軟在 2023 年於華盛頓州 Quincy 和芝加哥新設兩座 Circular Center，2023 會計年度雲端伺服器與零件的再利用與回收率是 89.4%（https://blogs.microsoft.com/on-the-issues/2024/05/15/microsoft-environmental-sustainability-report-2024/）。這段產業主要在美國和歐洲；翻新零件流向哪些國家，本組沒有查到。

### L3 電子廢棄物流向
根據 2024 年全球電子廢棄物監測，2022 年全球產生 6,200 萬噸電子廢棄物，只有 22.3% 有紀錄地被正規回收，預估 2030 年會增加到 8,200 萬噸（https://unitar.org/about/news-stories/press/global-e-waste-monitor-2024-electronic-waste-rising-five-times-faster-documented-e-waste-recycling）。《自然計算科學》2024 年的論文估計，光是大型語言模型，到 2030 年就可能累計產生 120 萬到 500 萬噸電子廢棄物；延長設備使用與零件再利用可以減少約 42%（https://www.scientificamerican.com/article/generative-ai-could-generate-millions-more-tons-of-e-waste-by-2030/）。這些廢棄物的流向往往是從北方到南方。巴塞爾行動網絡 2025 年的報告指出，2023 年到 2025 年初，10 家美國公司出口了超過 1 萬櫃、價值超過 10 億美元的疑似電子廢棄物，主要運往馬來西亞（https://www.pbs.org/newshour/world/discarded-electronics-from-u-s-causing-e-waste-tsunami-in-southeast-asia-watchdog-says）。馬來西亞在 2024 年到 2025 年 2 月間查扣約 38 億令吉的電子廢棄物、逮捕 538 人；泰國在 2025 年 6 月把禁止進口的品項擴大到 463 項。西非的情況可以參考 S1-T057 Agbogbloshie。

**區域補充（2026-12-17 第三輪）**：
- 13 個拉美國家 2019 年產生 130 萬噸電子廢棄物，只有約 3% 被妥善處理（全球平均 17.4%），裝置汰換的末端負擔多落在非正式處理（2022，https://unitar.org/about/news-stories/news/97-latin-americas-e-waste-improperly-managed-includes-annual-17-billion-recoverable-materials）。（S6-T273）

### L4 回收與城市採礦
「城市採礦」是指從廢棄電子產品中回收金、銀、銅、稀土等材料。高階冶煉回收集中在少數業者：比利時 Umicore 在 2015 年宣布把霍博肯廠的處理量從每年 35 萬噸擴大到 50 萬噸，可回收 17 種金屬（https://www.umicore.com/en/media/newsroom/hoboken-expansion/）。日本在東京奧運從 78,985 噸舊電子產品中提煉金屬，製成約 5,000 面獎牌（https://www.tokyoupdates.metro.tokyo.lg.jp/en/post-277/）。稀土磁鐵回收剛起步：電子廢棄物回收只能滿足約 1% 的稀土需求（2022，見 L3 的監測報告）；英國伯明罕在 2026 年 1 月啟用以氫處理法回收硬碟等產品磁鐵的工廠，單班年產約 100 噸（https://www.birmingham.ac.uk/news/2026/world-leading-rare-earth-magnet-recycling-facility-launches-in-west-midlands）。電池回收業者 Redwood 在 2025 年用 805 組退役電動車電池，為 AI 資料中心供電（63 MWh）。回收產能主要在歐美日，原料和非正規拆解則多在南方國家。

## M 跨段治理

### M1 半導體補貼
各國以補貼和租稅優惠爭取晶片產能。美國晶片法案見 S3-T155。歐盟晶片法案在 2023 年 9 月 21 日生效，預計帶動逾 430 億歐元的公共投資（https://digital-strategy.ec.europa.eu/en/factpages/chips-act ，2024 年版；2026 年版改稱已帶動逾 800 億歐元已宣布或規劃中的投資，https://digital-strategy.ec.europa.eu/en/policies/european-chips-act ）。中國的「大基金」三期在 2024 年 5 月成立，註冊資本 3,440 億人民幣（https://thestar.com.my/business/business-news/2024/05/27/china-sets-up-third-fund-with-us475bil-to-boost-semiconductor-sector）。日本在 2024 年 11 月宣布到 2030 年投入 10 兆日圓，重點包括 Rapidus（https://www.silicon.co.uk/e-regulation/japan-chip-subsidies-588219）。韓國在 2025 年 2 月提高半導體投資的抵稅率，大企業從 15% 提高到 20%（https://view.asiae.co.kr/en/article/2025022715351457043）。印度在 2024 年核准塔塔與台灣力積電合作的 Dholera 晶圓廠，投資 91,000 crore 盧比，政府負擔約一半（https://inc42.com/?p=445693）。補貼由各國納稅人負擔，產能則集中到少數國家和企業。

### M2 AI 擴散規則、產業政策與關稅
美國以出口規則決定哪些國家能取得 AI 算力。拜登政府在 2025 年 1 月 15 日公布 AI 擴散規則，把國家分成三級，限制 AI 晶片的出口；川普政府在 5 月 13 日、生效之前撤銷這項規則（https://www.bis.gov/press-release/department-commerce-announces-rescission-biden-era-artificial-intelligence-diffusion-rule-strengthens），之後改以雙邊交易處理，例如和沙烏地的 HUMAIN 合作（見 J5）。2025 年 7 月的美國 AI 行動計畫有三大支柱，其中之一是「向盟友出口美國 AI」（https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf）。2025 年 4 月，商務部依 232 條款對半導體及製造設備的進口展開國安調查，為課徵關稅鋪路（https://www.federalregister.gov/api/v1/documents/2025-06591.json）。這類規則的成本主要由第三國和出口晶片的國家（台、韓、日）承擔。2022 年起的先進運算出口管制見 S3-T159，礦產出口管制由第 1 組收錄。

**區域補充（2026-12-17 第三輪）**：
- 巴西 2025 年以 Redata 稅制吸引資料中心，換取 100% 清潔電力、每度電 0.05 公升用水上限與 10% 算力留給國內市場等條件，是南方國家把設施負擔換成在地回饋的嘗試（2025，https://www.mayerbrown.com/en/insights/publications/2025/09/pm-1318-the-special-tax-regime-for-data-centers-redata-from-tax-environmental-and-energy-perspectives）。（S6-T266）
- 伊朗不直接買晶片，而是取得以 16 顆 Nvidia A800 訓練 AI 的中國衛星操作權，美國 2026 年制裁衛星公司（2026，https://interestingengineering.com/military/nvidia-chips-train-chinese-satellite）。（S6-T290）
- 盧安達以峰會凝聚非洲 AI 政策：2025 年《非洲 AI 宣言》提出 600 億美元非洲 AI 基金與區域主權算力（2025，https://aiexpoafrica.com/africa-declaration-on-artificial-intelligence/ ；2025，https://itweb.africa/article/africa-plans-to-establish-a-60-billion-ai-fund/mQwkoq6Y3ezM3r9A）。（S6-T304）

### M3 關鍵礦產聯盟
已開發國家以聯盟和協議確保 AI 和能源轉型需要的礦產。美國在 2022 年 6 月發起礦產安全夥伴關係，成員包括澳洲、加拿大、日本、韓國、歐盟等（https://www.iea.org/policies/16066-minerals-security-partnership）。歐盟關鍵原物料法在 2024 年通過，設定 2030 年的目標：本地開採至少 10%、本地加工至少 40%、回收至少 25%，而且單一第三國的供應不得超過 65%（https://single-market-economy.ec.europa.eu/sectors/raw-materials/areas-specific-interest/critical-raw-materials/critical-raw-materials-act_en）。2025 年 4 月 30 日，美國和烏克蘭簽署礦產協議，成立重建投資基金（https://home.treasury.gov/news/press-releases/sb0126）。同年 6 月，G7 通過關鍵礦產行動計畫，要以標準和可追溯性建立市場（https://www.pm.gc.ca/en/news/statements/2025/06/17/g7-critical-minerals-action-plan）。這些聯盟的主導者是消費國；資源國能分到多少利益，要看能力建設和開發融資的承諾能不能落實。

**區域補充（2026-12-17 第三輪）**：
- 美澳 2025 年 10 月簽署關鍵礦產架構，各出至少 10 億美元支持 85 億美元計畫，包括可供全球約 10% 鎵的 Wagerup 回收計畫（2025，https://www.pm.gov.au/media/historic-critical-minerals-framework-signed-president-trump-and-prime-minister-albanese）。（S6-T255）
- 安哥拉、尚比亞與剛果的內陸礦產出口走廊被美國開發金融納入關鍵礦產布局：DFC 2025 年簽約翻修約 1,300 公里鐵路，目標運量提高十倍至 460 萬公噸（2025，https://dfc.gov/media/press-releases/dfc-ceo-ben-black-signs-loan-agreement-lobito-atlantic-railway-securing）。（S6-T291）
- 辛巴威用出口禁令要求在地加工：2022 年 12 月禁止鋰原礦出口，2025 年宣布 2027 年起連鋰精礦也禁出口（2022、2025，https://www.iea.org/policies/28974-export-control-on-lithium-ore-in-zimbabwe）。（S6-T292）

### M4 AI 法
各國的 AI 規範大致分成幾種模式。歐盟 AI 法見 S3-T162。韓國 AI 基本法在 2024 年 12 月通過，2026 年 1 月 22 日施行，規範「高影響 AI」並要求標示生成式 AI 的產出，境外業者必須指定在韓國的代表（https://fpf.org/blog/south-koreas-new-ai-framework-act-a-balancing-act-between-innovation-and-regulation/）。中國以分段式規則管理：先有 2023 年的暫行辦法和備案制度，2025 年 9 月 1 日又施行 AI 生成內容標識辦法（https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm）。美國沒有聯邦層級的 AI 法，由州法補上：加州 SB 53 在 2025 年 9 月簽署，要求前沿模型開發者公開安全框架、通報重大事件（https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/）。國際層級有 2023 年的 G7 廣島 AI 進程和 2024 年 3 月的聯合國大會首份 AI 決議（https://news.un.org/en/story/2024/03/1147831）。2025 年 8 月 26 日，聯合國大會以第 79/325 號決議（共識通過）設立 40 名成員的「獨立國際 AI 科學小組」與「AI 治理全球對話」（https://www.un.org/independent-international-scientific-panel-ai/en/faq ）。

**區域補充（2026-12-17 第三輪）**：
- 巴西參議院 2024 年 12 月通過 PL 2338 AI 法案，採風險分級並規定商業 AI 使用受保護內容訓練須付報酬給權利人，把訓練資料的價值分配寫進南方國家的法律（2024，https://www12.senado.leg.br/noticias/materias/2024/12/10/senado-aprova-regulamentacao-da-inteligencia-artificial-texto-vai-a-camara）。（S6-T268）
- 土耳其 2024 年 6 月把仿 EU AI Act 的人工智慧法草案送交國會，最高罰款為年營業額 7%（2024，https://cms.law/en/tur/legal-updates/new-turkish-ai-law-on-the-horizon）。（S6-T287）

### M5 電子廢棄物規範
巴塞爾公約的電子廢棄物修正案在 2022 年 6 月通過、2025 年 1 月 1 日生效。修正後，非有害的電子廢棄物跨境運送也必須事先取得進口國同意（https://www.basel.int/Implementation/Ewaste/EwasteAmendments/Overview/tabid/9266/Default.aspx）。歐盟的 WEEE 指令在 2003 年生效、2012 年改版，建立生產者延伸責任制度；執委會在 2025 年 7 月發布評估，再決定是否修法（https://environment.ec.europa.eu/topics/waste-and-recycling/waste-electrical-and-electronic-equipment-weee_en）。規則雖然收緊，L3 的案例顯示，以假申報方式把電子廢棄物運往東南亞的情況在 2025 年仍然大量存在。巴塞爾公約本身見 S1-T245。

**區域補充（2026-12-17 第三輪）**：
- 印度 2023 年起以 EPR 憑證要求生產者負擔回收，2024-25 財年電子廢棄物達 140 萬噸，業者估計非正式部門仍處理約 75%（2025，https://thedailybrief.zerodha.com/p/how-indias-e-waste-rules-found-their）。（S6-T253）
- 奈及利亞以 EPR 制度承接歐洲流入的舊電子產品：2022 年修訂法規、年產電子廢棄物約 4.97 億公斤（ITU，https://www.itu.int/en/ITU-D/Environment/Pages/Priority-Areas/E-waste/Country%20Pages/Nigeria.aspx ），非洲每年損失 3.4–3.8 億歐元 EPR 費用（2025，https://meta.eeb.org/2025/08/26/when-europes-electronics-become-africas-waste-a-nigerian-take-on-producer-responsibility/）。（S6-T305）

