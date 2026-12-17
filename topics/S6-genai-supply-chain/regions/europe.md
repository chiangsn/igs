# 歐洲

> 事件表由 `data/timeline.csv` 自動產生（region = `Europe`，共 25 筆；data 8、governance 4、chips 3、waste 2、energy 2、datacenter 2、models 2、equipment 1、materials 1）。`T###` 為 `S6-T###`。敘事只根據事件的 outcome 撰寫。

## 在鏈上的位置
歐洲在 GenAI 產業鏈上掌握的是少數不可替代的上游技術節點，而不是大量製造。ASML 的極紫外光微影機依賴德國蔡司 SMT 的光學元件：ASML 2016 年以 10 億歐元取得蔡司 SMT 24.9% 股權，2024 年報指蔡司是關鍵光學元件的唯一供應商，ASML 的出貨量受蔡司產能限制（T016）。晶片設計的指令集也有歐洲節點：英國 Arm 的授權涵蓋幾乎所有手機晶片與多數雲端自研 CPU，NVIDIA 2020 年以 400 億美元收購的計畫在 2022 年終止，Arm 維持中立授權商地位（T025）；RISC-V 基金會則因擔心美中貿易戰下的技術限制，2020 年由美國遷到瑞士（T024）。但歐洲在材料端也很脆弱：2022 年俄烏戰爭使供應約 45–54% 半導體級氖氣的兩家烏克蘭廠停產（路透估計）（T006）。

歐盟以產業政策想把製造與原料拉回區內。《歐洲晶片法》2023 年生效，執委會 2022 年提案時目標動員逾 430 億歐元公私投資（T218）；最大案是台積電與 Bosch、Infineon、NXP 合資的德勒斯登 ESMC，2024 年動土、總投資約 100 億歐元、德國補助 50 億歐元，主要做 28/22 與 16/12 奈米，預計 2027 年投產（T031）。2024 年的《關鍵原物料法》設定 2030 年本地開採 10%、加工 40%、回收 25%、單一第三國供應不超過 65% 的目標（T227）；2025 年美烏礦產協議則把戰時的礦產權益換成安全與資金支持（T240）。模型層方面，EuroHPC 至 2025 年 10 月選出 19 座 AI 工廠，2025 年宣布 InvestAI 以 200 億歐元建 AI 超級工廠（T170）；Mistral AI 2025 年 17 億歐元的 C 輪由 ASML 領投，被視為降低對美中模型依賴的布局（T175）。

資料中心與能源這一段，歐洲多半是美國雲端業者的落腳地，承擔電力與水的壓力。愛爾蘭資料中心用電占全國比例由 2015 年 5% 升到 2024 年 22%，2021 年起都柏林地區實質暫停新接電，2025 年新政策要求新資料中心自備等量發電或儲能（T078）。西班牙乾燥內陸以便宜土地與再生能源吸引業者：AWS 2024 年宣布在亞拉岡投資 157 億歐元，2026 年再加碼至總計 337 億歐元（T068）；Meta 在塔拉韋拉的資料中心取用塔霍河流域的水，用水估計從 2023 年初期文件每年最高 48 億公升下修到 2026 年地方政府稱約 2 億公升，在地團體以乾旱為由反對（T080）。北歐則以水力與寒冷氣候吸引 AI 機房，2025 年宣布的挪威 Stargate 初期 230MW、目標 2026 年底 10 萬顆 Nvidia GPU（T074）。

歐洲最突出的角色在訓練資料的規範。2019 年的 DSM 指令第 4 條讓權利人可用機器可讀方式退出文字與資料探勘，是 robots.txt 與「退出」機制的法律依據（T103）。愛爾蘭資料保護委員會在 2024 年使 Meta 暫停以歐盟用戶公開內容訓練 AI（2025 年以選擇退出的方式恢復）（T126），並使 X 承諾永久停止以歐盟貼文訓練 Grok（T127）。司法與民間行動則顯示界線仍模糊：2023 年丹麥 Rights Alliance 使收錄約 19.6 萬本盜版書的 Books3 被下架（T110），但 2025 年英國法院在 Getty 訴 Stability AI 案判定模型本身不構成侵權複製物，訓練地點在英國境外使英國法難以處理訓練行為（T112）。同時，歐洲內容也正被商品化：Taylor & Francis 與 Microsoft 的授權首年逾 1,000 萬美元、Wiley 預計 AI 授權收入 4,400 萬美元（2024），作者事前不知或不能退出（T118）；2026 年 Cloudflare 收購英國資料市集 Human Native（T143）；挪威國家圖書館則以約 200 年的法定送存館藏訓練模型，並研究作者補償機制（T105）。

鏈的末端，歐盟 2003 年起以 WEEE 指令建立生產者延伸責任，2025 年發布評估以決定是否修法（T209）。比利時 Umicore 霍博肯廠 2015 年擴產至每年 50 萬噸，可從含電子廢料的原料回收 17 種金屬，高階貴金屬回收集中在少數歐洲與日本冶煉廠（T195）；2026 年英國伯明罕啟用稀土磁鐵回收廠，是英國 25 年來首次商業生產稀土磁鐵（T207）。

## 主要主題
- 上游技術咽喉：EUV 光學與指令集授權（T016、T024、T025）。
- 材料脆弱性與戰爭：烏克蘭氖氣停產、美烏礦產協議（T006、T240）。
- 產業政策回流：晶片法、ESMC、關鍵原物料法（T218、T031、T227）。
- 資料中心的電與水：愛爾蘭接電暫停、西班牙用水爭議、北歐水力（T078、T068、T080、T074）。
- 訓練資料的退出機制與資料保護機關（T103、T126、T127）。
- 盜版資料、訴訟與授權市場（T110、T112、T118、T143、T105）。
- 歐洲的主權模型與算力（T170、T175）。
- 回收與生產者延伸責任（T209、T195、T207）。

## 概念框架
武器化的相互依賴、關鍵礦產、文字與資料探勘例外、訓練資料授權市場、AI 的用水足跡（見 `data/concepts.csv`）。

## 跨區連結
歐洲事件的另一端多半是美國企業：AWS、Meta、OpenAI 在西班牙、愛爾蘭、挪威的資料中心與訓練資料爭議（T068、T080、T074、T126、T127），學術出版社與 Microsoft 的授權（T118），以及 Arm 與 RISC-V 的美中科技競爭背景（T025、T024）；ESMC 由台灣的台積電主導（T031），Arm 則曾由日本軟銀持有（T025）。Human Native 併入 Cloudflare（T143）連到 Cloudflare 的按次付費爬取（T133，列在 Global）；奈及利亞的生產者責任法規（T305）引用 WEEE 指令（T209），指出歐盟制度對出口到區外的產品沒有費用轉移機制。其他主題方面，TDM 例外（T103）連到 S3-T162，晶片法（T218）連到 S3-T155，Meta 與 X 的訓練資料爭議（T126、T127）連到 S3-T148，挪威 Stargate（T074）連到 S3-T141，Mistral（T175）連到 S3-T161，伯明罕稀土磁鐵回收（T207）連到 S1-T111 與 S3-T207。

## 事件表

| id | 年代 | 國家 | 事件 | 層 |
|---|---|---|---|---|
| T209 | 2003–2025 | Belgium | 歐盟廢電子電機設備指令 (EU WEEE Directive) | governance |
| T195 | 2015 | Belgium | Umicore 霍博肯貴金屬回收廠擴產 (Umicore Hoboken recycling expansion) | waste |
| T016 | 2016–2026 | Germany;Netherlands | ASML 入股蔡司 SMT 與 EUV 光學獨家供應 (ASML stake in Carl Zeiss SMT and exclusive EUV optics supply) | equipment |
| T103 | 2019 | Belgium | 歐盟數位單一市場著作權指令的文字與資料探勘例外 (EU DSM Directive text and data mining exceptions) | data |
| T024 | 2020 | Switzerland;United States | RISC-V 基金會遷往瑞士 (RISC-V Foundation relocates to Switzerland) | chips |
| T025 | 2020–2022 | United Kingdom;Japan;United States | NVIDIA 收購 Arm 案告吹 (NVIDIA's acquisition of Arm collapses) | chips |
| T078 | 2021–2025 | Ireland | 愛爾蘭都柏林資料中心接電暫停與 2025 新政策 (Ireland data centre grid moratorium and CRU connection policy) | energy |
| T105 | 2021–2025 | Norway | 挪威國家圖書館以館藏建立語言模型 (National Library of Norway AI Lab corpora) | data |
| T006 | 2022 | Ukraine;Russia | 俄烏戰爭使烏克蘭半導體級氖氣停產 (Russia's invasion halts Ukrainian semiconductor-grade neon output) | materials |
| T080 | 2023–2026 | Spain;United States | 西班牙塔拉韋拉 Meta 資料中心用水爭議 (Meta data center water dispute in Talavera de la Reina) | energy |
| T110 | 2023 | Denmark;United States | 丹麥權利聯盟下架 Books3 盜版書資料集 (Rights Alliance takedown of Books3) | data |
| T112 | 2023–2025 | United Kingdom;United States | Getty Images 訴 Stability AI 英國判決 (Getty Images v Stability AI, UK High Court) | data |
| T218 | 2023 | Belgium | 歐盟晶片法案生效 (European Chips Act enters into force) | governance |
| T031 | 2024–2027 | Germany;Taiwan | 台積電德勒斯登 ESMC 動土 (ESMC breaks ground in Dresden) | chips |
| T068 | 2024–2026 | Spain;United States | AWS 在西班牙亞拉岡投資 157 億歐元 (AWS €15.7bn data center investment in Aragón) | datacenter |
| T118 | 2024 | United Kingdom;United States | 學術出版社出售論文供 AI 訓練 (Taylor & Francis and Wiley AI licensing deals) | data |
| T126 | 2024–2025 | Ireland;United States | Meta 以歐盟用戶公開內容訓練 AI 的暫停與恢復 (Meta EU user-data AI training pause and resumption) | data |
| T127 | 2024 | Ireland;United States | 愛爾蘭 DPC 對 X 以歐盟貼文訓練 Grok 提起訴訟 (Irish DPC proceedings against X over Grok training) | data |
| T170 | 2024–2026 | Czechia;Lithuania;Netherlands;Poland;Romania;Spain | 歐盟 AI 工廠與 AI 超級工廠計畫 (EU AI Factories and AI Gigafactories) | models |
| T227 | 2024–2030 | Belgium | 歐盟關鍵原物料法 (EU Critical Raw Materials Act) | governance |
| T074 | 2025–2026 | Norway;United Kingdom;United States | 挪威 Stargate Norway（納爾維克）(Stargate Norway near Narvik) | datacenter |
| T175 | 2025 | France;Netherlands | ASML 領投 Mistral AI C 輪 (ASML leads Mistral AI Series C) | models |
| T240 | 2025 | Ukraine;United States | 美烏礦產協議與重建投資基金 (US–Ukraine minerals deal and Reconstruction Investment Fund) | governance |
| T143 | 2026 | United Kingdom;United States | Cloudflare 收購 AI 資料授權市集 Human Native (Cloudflare acquires Human Native) | data |
| T207 | 2026 | United Kingdom | 英國伯明罕稀土磁鐵回收廠啟用 (HyProMag rare earth magnet recycling facility, Birmingham) | waste |
