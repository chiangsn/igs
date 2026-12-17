# 南亞

> 事件表由 `data/timeline.csv` 自動產生（region = `South Asia`，共 16 筆；data 2、models 2、governance 2、labor 2、consumer 2、waste 1、chips 1、datacenter 1、capital 1、materials 1、energy 1）。`T###` 為 `S6-T###`。敘事只根據事件的 outcome 撰寫。

## 在鏈上的位置
南亞（以印度為主）在產業鏈上的位置是「以補貼承接部分環節」。製造層，印度承接記憶體鏈中勞力與土地密集的後段封測：美光 2023 年宣布在古吉拉特 Sanand 建封測廠，中央補助總成本 50%、邦政府再給 20%（T244）；2024 年核准由台灣力積電技術支援的塔塔 Dholera 晶圓廠，政府負擔約五成（T225）；2025 年再以 7,280 crore 盧比補助稀土永磁製造，試圖把中游加工留在國內（T246）。算力層，IndiaAI Mission 2024 年通過五年 10,372 crore 盧比預算（T169），2025 年招標取得 18,693 顆 GPU、多為 NVIDIA H100，由本地業者提供、政府補貼約 40%，補貼落在本地 GPU 雲業者，晶片仍是美國的（T245）。Google 2025 年宣布五年 150 億美元在維沙卡帕特南建 1GW AI 資料中心（T071）；巴基斯坦則在 2025 年撥出 2,000 MW 閒置電力給比特幣挖礦與 AI 資料中心（T249）。

資料與勞動層，南亞既是語料與標註的來源，也承擔平台的風險。印度以國家主導建立 22 種語言的語料（T106），Karya 讓農村工作者以母語製作資料、時薪約 5 美元，並把轉售權利金分回給資料生產者（T248）；孟加拉 2024 年斷網約五天，接案業者估計 7 月損失至少 3 億美元，政治風險直接落在線上勞工身上（T250）。ANI 2024 年在德里高等法院控告 OpenAI，是全球南方首宗重大 LLM 著作權訴訟（T121），印度 2025 年的個資規則也影響模型業者在印度蒐集與訓練資料的條件（T254）。

消費與廢棄層，GenAI 直接衝擊以人力計價的印度 IT 外包：TCS 2025 年宣布裁減約 12,200 人，客戶要求新合約降價 20–30%（T247）。小國要求外國平台負責的能力有限：斯里蘭卡 2024 年通過《網路安全法》（T251），尼泊爾 2025 年封鎖 26 個未登記平台引發 Z 世代抗議、至少 19 人死亡（T252）。印度電子廢棄物 2024-25 財年達 140 萬噸，業者估計非正式部門仍處理約 75%（T253）。

## 主要主題
- 以補貼承接封測、晶圓廠與稀土磁鐵（T225、T244、T246）。
- 政府補貼租用美國晶片的算力（T169、T245）。
- 外國雲端投資與電力招商（T071、T249）。
- 在地語言語料與標註勞動（T106、T248）。
- 平台勞動的政治風險（T250）。
- 全球南方的 LLM 著作權訴訟與個資規則（T121、T254）。
- IT 外包與平台治理受到的衝擊（T247、T251、T252）。
- 電子廢棄物與生產者責任（T253）。

## 概念框架
主權 AI、算力與算力治理、AI 的數位勞動、數位落差與 AI 落差、電子廢棄物與巴塞爾公約（見 `data/concepts.csv`）。

## 跨區連結
南亞的事件多與美國和東亞相連。美光 Sanand 封測廠（T244）連到塔塔與力積電的 Dholera 晶圓廠（T225），後者連到 S3-T120；稀土磁鐵計畫（T246）連到馬來西亞 Lynas 的重稀土分離（T011）。電子廢棄物規則（T253）連到 S1-T086 與巴塞爾公約電子廢棄物修正案（T215）。Karya（T248）以 Microsoft 為主要客戶，並連到 Bhashini（T106）；孟加拉斷網（T250）連到 Remotasks 撤出肯亞、奈及利亞與巴基斯坦（T156）；GPU 運算池（T245）連到 IndiaAI Mission（T169），使用的是美國晶片。ANI 訴 OpenAI（T121）與個資規則（T254）相連；Google 維沙卡帕特南樞紐（T071）、尼泊爾封鎖的 Facebook、YouTube 等平台（T252）也都是美國企業在南亞的事件。

## 事件表

| id | 年代 | 國家 | 事件 | 層 |
|---|---|---|---|---|
| T106 | 2022–2026 | India | 印度 Bhashini 國家語言翻譯任務與 AI4Bharat 資料管理單位 (Bhashini and AI4Bharat Data Management Unit) | data |
| T253 | 2022–2025 | India | 印度《電子廢棄物管理規則》2022 與 EPR 憑證市場 (India E-Waste (Management) Rules 2022) | waste |
| T244 | 2023–2026 | India;United States | 美光在古吉拉特 Sanand 建封測廠 (Micron assembly and test facility in Sanand, Gujarat) | chips |
| T121 | 2024–2026 | India;United States | 印度 ANI 訴 OpenAI 案 (ANI Media v. OpenAI, Delhi High Court) | data |
| T169 | 2024–2026 | India | 印度 IndiaAI Mission 獲內閣通過 (IndiaAI Mission approved) | models |
| T225 | 2024 | India;Taiwan | 印度核准首座晶圓廠：塔塔與力積電 (India approves Tata–PSMC fab at Dholera) | governance |
| T248 | 2024 | India;United States | Karya 付費農村工作者製作印度語言 AI 資料 (Karya pays rural Indians to build local-language AI datasets) | labor |
| T250 | 2024 | Bangladesh | 孟加拉斷網重創線上接案工作者 (Bangladesh internet blackout hits online freelancers) | labor |
| T251 | 2024 | Sri Lanka | 斯里蘭卡《網路安全法》 (Sri Lanka Online Safety Act) | models |
| T071 | 2025–2026 | India;United States | Google 在印度維沙卡帕特南建 AI 樞紐 (Google $15bn AI hub in Visakhapatnam) | datacenter |
| T245 | 2025 | India;United States | IndiaAI 補貼 GPU 運算池上線 (IndiaAI subsidised GPU compute pool and portal) | capital |
| T246 | 2025 | India | 印度燒結稀土永磁製造補助計畫 (Scheme to Promote Manufacturing of Sintered Rare Earth Permanent Magnets) | materials |
| T247 | 2025–2026 | India | 塔塔顧問服務裁員約 12,000 人 (TCS to cut about 12,000 jobs) | consumer |
| T249 | 2025 | Pakistan | 巴基斯坦撥 2,000 MW 電力給比特幣挖礦與 AI 資料中心 (Pakistan allocates 2,000 MW to bitcoin mining and AI data centres) | energy |
| T252 | 2025 | Nepal;United States | 尼泊爾封鎖 26 個未登記社群平台與 Z 世代抗議 (Nepal blocks 26 unregistered platforms, Gen Z protests) | consumer |
| T254 | 2025–2027 | India | 印度《數位個人資料保護規則》2025 (Digital Personal Data Protection Rules, 2025) | governance |
