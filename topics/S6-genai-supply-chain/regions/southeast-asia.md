# 東南亞

> 事件表由 `data/timeline.csv` 自動產生（region = `Southeast Asia`，共 23 筆；hardware 5、materials 3、chips 3、waste 3、datacenter 2、equipment 2、consumer 2、energy 1、data 1、governance 1）。`T###` 為 `S6-T###`。敘事只根據事件的 outcome 撰寫。

## 在鏈上的位置
東南亞在產業鏈的兩端承擔負擔：上游的採礦與下游的電子廢棄物。印尼邦加勿里洞的錫用於電子焊料，PT Timah 特許區 2015–2022 年被非法開採，估計環境損害約 271 兆印尼盾（T003）；緬甸克欽邦輸往中國的重稀土氧化物由 2021 年 19,500 噸增至 2023 年 41,700 噸，化學溶劑汙染水源與農地，價值則經中國分離廠進入全球磁鐵供應鏈（T004）。馬來西亞關丹的 Lynas 廠 2025 年成為中國以外首家商業化重稀土分離業者，該廠過去曾因放射性廢料引發在地抗爭（T011）。在另一端，BAN 2025 年報告指每月約 2,000 個貨櫃舊電子產品離開美國港口，主要流向馬來西亞，其次印尼、泰國、菲律賓（T199）；馬來西亞 2024 年 1 月至 2025 年 2 月查扣約 38 億令吉電子廢棄物（T202），泰國 2025 年把禁止進口品項增至 463 項（T205）。

中段則是「中國以外」產能的承接地，以封測、零組件與組裝為主。Amkor 2023 年在越南北寧啟用封測廠（T027），英特爾檳城封裝廠暫停後重啟（T035），日月光 2025 年收購亞德諾檳城廠（T041），MKS 2026 年在檳城開設設備零組件工廠（T022），ASML 的荷蘭供應商也往新加坡、越南、馬來西亞設廠（T021）。泰國 2022 年至 2025 年中有逾 180 件 PCB 投資案、申請者多為中國與台灣企業，泰國承接用地、用水與廢水處理的負擔（T047）；廣達、鴻海、台達與美超微在泰國、越南、馬來西亞擴充伺服器與電源產能（T049、T052、T053）。

資料中心方面，新加坡 2019 年暫停新資料中心（T076），需求外溢到柔佛，2024 年容量逾 1,500MW、2026 年規劃中 8,542MW，用水與電網壓力落在柔佛（T063）；2026 年 Gelang Patah 居民抗議施工揚塵與用水（T075）。新加坡與馬來西亞也是管制晶片的轉運通道：2025 年新加坡起訴三人謊報最終用戶、轉運約 3.9 億美元伺服器（T059），馬來西亞同年對美國原產 AI 晶片實施戰略貿易許可，轉運國接手執法負擔（T236）。

消費與勞動層，菲律賓 BPO 約 170 萬人、約七成需求來自北美，IMF 2025 年評估是被取代風險比例最高的產業（T190），但業者自報 2025 年從業人數仍增至 168 萬（T191）。模型層，新加坡 SEA-LION 以 11 種東南亞語言訓練，但東南亞語料僅約 13%、英文約 63%（T113）。

## 主要主題
- 錫與重稀土的開採負擔（T003、T004、T011）。
- 「中國以外」產能轉移：封測、設備零組件與 PCB（T021、T022、T027、T035、T041、T047）。
- 台灣與美國伺服器、電源廠商在東南亞擴產（T049、T052、T053）。
- 新加坡暫停與柔佛資料中心外溢（T063、T075、T076）。
- 管制晶片的轉運與執法（T059、T236）。
- 美國電子廢棄物流入與各國取締（T199、T202、T205）。
- 客服外包勞動面對 AI 替代（T190、T191）。
- 區域語言模型的語料政治（T113）。

## 概念框架
新榨取主義、友岸外包、轉運、電子廢棄物與巴塞爾公約、負擔轉嫁（見 `data/concepts.csv`）。

## 跨區連結
東南亞的事件多半一端連北美或東亞。電子廢棄物三件（T199、T202、T205）都連到 S1-T057，T199 的來源是美國，T202 的工廠據稱由中國籍人士經營。新加坡伺服器詐欺案（T059）與馬來西亞晶片許可（T236）連到 S3-T159，也與美國司法部經新加坡、馬來西亞、泰國的 GPU 走私起訴（T060）相關。Lynas 關丹廠（T011）是澳洲企業，連到 S1-T111 與 S1-T096，並被印度稀土磁鐵計畫（T246）、澳洲 Iluka 精煉廠（T256）與美澳礦產架構（T255）引用；克欽重稀土（T004）流向中國。日月光檳城（T041）連到 S1-T168；柔佛資料中心熱潮（T063）被澳洲 AirTrunk 收購案（T257）引用。生產轉移的資本來源包括美國（T027、T035、T049、T022）、台灣（T041、T047、T052、T053）、中國（T047）與荷蘭（T021），菲律賓 BPO（T190）的需求約七成來自北美。

## 事件表

| id | 年代 | 國家 | 事件 | 層 |
|---|---|---|---|---|
| T003 | 2015–2024 | Indonesia | 印尼邦加勿里洞非法錫礦與 PT Timah 貪腐案 (Illegal tin mining and PT Timah corruption case, Bangka Belitung) | materials |
| T076 | 2019–2025 | Singapore | 新加坡暫停新資料中心與綠色試點 (Singapore data centre moratorium and green pilot) | energy |
| T004 | 2021–2026 | Myanmar;China | 緬甸克欽邦重稀土開採擴張 (Heavy rare earth mining boom in Kachin State, Myanmar) | materials |
| T063 | 2021–2026 | Malaysia;Singapore | 柔佛資料中心熱潮 (Johor data center boom) | datacenter |
| T047 | 2022–2026 | Thailand;China;Taiwan | 泰國印刷電路板投資潮 (Thailand PCB investment boom) | hardware |
| T027 | 2023–2035 | Vietnam;United States | Amkor 越南北寧封測廠開幕 (Amkor opens Bac Ninh packaging plant in Vietnam) | chips |
| T049 | 2023–2024 | Malaysia;United States | 美超微馬來西亞柔佛廠 (Supermicro Malaysia manufacturing campus) | hardware |
| T113 | 2023–2026 | Singapore | 新加坡 SEA-LION 東南亞語言模型 (AI Singapore SEA-LION) | data |
| T199 | 2023–2025 | Malaysia;Indonesia;Thailand;Philippines;United Arab Emirates;United States | 巴塞爾行動網絡揭露美國電子廢棄物輸往東南亞 (BAN 'Brokers of Shame' report) | waste |
| T035 | 2024–2027 | Malaysia;United States | 英特爾檳城先進封裝廠暫停後重啟 (Intel's Penang advanced packaging plant paused, then readied) | chips |
| T052 | 2024 | Thailand;Vietnam;Taiwan | 台灣伺服器廠擴產東南亞（廣達泰國、鴻海越南）(Taiwanese server makers expand in Southeast Asia) | hardware |
| T053 | 2024–2025 | Thailand;Taiwan | 台達泰國轉向 AI 資料中心電源與液冷 (Delta Electronics Thailand pivots to AI data-center power) | hardware |
| T202 | 2024–2025 | Malaysia;China | 馬來西亞全國取締非法電子廢棄物工廠 (Malaysia's Op Hazard crackdown on illegal e-waste plants) | waste |
| T011 | 2025 | Malaysia;Australia | Lynas 在馬來西亞產出中國以外首批分離重稀土 (Lynas produces first separated heavy rare earths outside China in Malaysia) | materials |
| T021 | 2025 | Singapore;Vietnam;Malaysia;Netherlands | ASML 供應商群聚移往東南亞 (ASML's suppliers expand en masse to Southeast Asia) | equipment |
| T041 | 2025–2026 | Malaysia;Taiwan;United States | 日月光收購亞德諾檳城廠 (ASE acquires Analog Devices' Penang plant) | chips |
| T059 | 2025 | Singapore;Malaysia;China;United States | 新加坡伺服器詐欺案（疑含 Nvidia 晶片）(Singapore server fraud case linked to Nvidia chips) | hardware |
| T190 | 2025 | Philippines;United States | IMF：菲律賓客服外包工作高度暴露於 AI (IMF: Philippine BPO highly exposed to AI) | consumer |
| T191 | 2025–2026 | Philippines | 菲律賓客服業 2025 年仍增至 168 萬人 (Philippine CX-BPM workforce grows to 1.68M in 2025) | consumer |
| T205 | 2025 | Thailand | 泰國擴大電子廢棄物進口禁令 (Thailand expands e-waste import ban) | waste |
| T236 | 2025 | Malaysia;United States | 馬來西亞對美國 AI 晶片實施戰略貿易許可 (Malaysia requires permits for US-origin AI chips) | governance |
| T022 | 2026 | Malaysia;United States | MKS 檳城超級中心工廠開幕 (MKS opens Supercenter Factory in Penang) | equipment |
| T075 | 2026 | Malaysia | 柔佛 Gelang Patah 居民抗議資料中心 (Gelang Patah residents protest data center, Johor) | datacenter |
