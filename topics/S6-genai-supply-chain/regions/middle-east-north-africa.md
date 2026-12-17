# 中東與北非

> 事件表由 `data/timeline.csv` 自動產生（region = `Middle East & North Africa`，共 20 筆；hardware 3、capital 3、models 2、labor 2、data 2、governance 2、datacenter 2、materials 2、chips 1、energy 1）。`T###` 為 `S6-T###`。敘事只根據事件的 outcome 撰寫。

## 在鏈上的位置
中東與北非在 GenAI 產業鏈上有三種很不一樣的位置：波灣國家以能源與資本買進算力，以色列是晶片與網通的技術節點，北非與黎凡特則提供通道與低薪勞動。波灣國家把石油資本轉進 AI：阿布達比 2024 年成立 MGX，目標數年內管理逾 1,000 億美元資產，後成為 Stargate 的出資者之一（T090）；沙烏地 PIF 2025 年成立 Humain，首期採購 1.8 萬顆 Nvidia GB300，目標 2030 年建 1.9GW 資料中心（T096）。2025 年宣布的 Stargate UAE 是 5GW 美阿 AI 園區內的 1GW 計畫，阿聯以能源與資本換取美國晶片與模型（T073）。這種交換附帶選邊：2024 年微軟以 15 億美元入股 G42，據報 G42 同意移除華為設備（T092）。代價之一是水：阿聯資料中心用水估計從 2025 年約 240 億公升增至 2030 年約 610 億公升，海灣國家多數飲用水靠海水淡化，卻還沒有管理資料中心用水的正式計畫（T289）。

波灣國家也想在模型與資料層取得位置。阿布達比 TII 2023 年開放 400 億參數的 Falcon 40B，是美中以外少數自研大型模型的案例（T165）；阿聯 2023 年的 Jais 在 3,950 億訓練 token 中阿拉伯語只有 1,160 億，以機器翻譯英文資料補足（T114）；卡達 2025 年的 Fanar 涵蓋多種阿拉伯語方言，但其中一個模型以 Google Gemma-2 續訓，底層仍依賴美國開放權重模型（T288）。

以色列則是美國科技業的研發與製造據點。Nvidia 2020 年以 70 億美元完成收購以色列 Mellanox，AI 資料中心的網通層因此併入 Nvidia（T279）；以色列政府 2023 年補助英特爾 32 億美元擴建 Kiryat Gat 晶圓廠（占 250 億美元投資的 12.8%），在戰事期間照常推動（T280）。Google 與 Amazon 2021 年起承接以色列政府 12 億美元的 Nimbus 雲端合約，2024 年 Google 解僱 28 名抗議員工，雲端與 AI 成為國家與軍方的基礎設施（T282）。

這個區域也是鏈上的通道與風險點。2021 年報導估計 17% 網路流量經埃及（分析者估計最高 30%），過境價格據報比其他路線高 50%，Google 據傳規劃經以色列、約旦、沙烏地繞開蘇伊士的海纜（T286）；2024 年紅海四條海纜疑遭沉船拖錨切斷，影響紅海約 25% 流量（T055）。材料方面，2026 年伊朗攻擊卡達 Ras Laffan，使約占全球 30–38% 的氦氣供應停擺，南韓 2025 年 64.7% 氦氣進口來自卡達（T013）；沙烏地 Ma'aden 2025 年與 MP Materials 宣布合資在沙烏地設稀土精煉廠，美國把部分「去中國化」的稀土分離產能放到海灣（T281）。管制也有漏洞：伊朗革命衛隊 2024 年同意付約 3,660 萬美元取得中國衛星的操作權，其遙測模型以 Nvidia A800 訓練，受制裁國不必直接買晶片也能取得 AI 能力（T290）。

勞動與領土爭議落在區域的邊緣。2022 年報導指摩洛哥約 1,400 名外包審核員處理 TikTok 中東與北非地區的內容，時薪約 2 美元（T283）；2021 年黎巴嫩的敘利亞難民被訓練做遠端影像與文字分類，資料勞動被包裝成難民就業方案（T284）。摩洛哥 2025 年以「數位主權」為號召，在西撒哈拉的 Dakhla 規劃 500MW 資料中心，計畫未經撒哈拉威人同意（T285）。規範方面，土耳其 2024 年送交國會的 AI 法草案仿 EU AI Act，顯示 AI 規範向歐盟周邊擴散（T287）。

## 主要主題
- 石油資本轉進算力：MGX、Humain、Stargate UAE（T090、T096、T073）。
- 在美中之間選邊與出口管制的漏洞（T092、T290）。
- 資料中心與海水淡化區的用水上限（T289）。
- 阿拉伯語模型與語料稀缺（T165、T114、T288）。
- 以色列的晶片、網通與軍用雲端（T279、T280、T282）。
- 海纜通道與戰爭風險（T286、T055）。
- 特用氣體與稀土：氦氣斷供、沙烏地稀土精煉（T013、T281）。
- 內容審核與標註的外包勞動、占領地的資料中心（T283、T284、T285）。

## 概念框架
主權 AI、武器化的相互依賴、食利國家、AI 的用水足跡、商業內容審核（見 `data/concepts.csv`）。

## 跨區連結
波灣與以色列事件的另一端多半是美國：美國晶片與模型換阿聯的能源與資本（T073、T092），Mellanox、Kiryat Gat、Nimbus 都是美國企業（T279、T280、T282）。Mellanox 與伊朗取得 AI 能力的案例（T279、T290）都連到北美的 GPU 走私起訴（T060）；Kiryat Gat（T280）連到東南亞的英特爾檳城封裝廠（T035）；沙烏地稀土合作（T281）連到北美的 MP Materials（T010）與 Global 的中國稀土管制（T231）；土耳其 AI 法草案（T287）連到北美的加州 SB 53（T242）。卡達氦氣斷供（T013）衝擊東亞的南韓。勞動方面，黎巴嫩難民標註（T284）連到 Global 的資料工作者調查（T155）與拉美的委內瑞拉標註（T145）；摩洛哥審核員（T283）連到哥倫比亞的 Teleperformance（T150）與奈洛比的非洲內容審核員工會（T152）。埃及海纜樞紐（T286）連到紅海斷纜（T055）、2Africa 海纜（T045，列在撒哈拉以南非洲）與 S3-T006、S3-T140；撒哈拉以南非洲的肯亞地熱資料中心由 G42 承建（T069），南非的 AI 工廠也引用 Stargate UAE（T295、T073）。Dakhla 資料中心（T285）連到 S1-T289 與 S3-T231。

## 事件表

| id | 年代 | 國家 | 事件 | 層 |
|---|---|---|---|---|
| T279 | 2019–2020 | Israel;United States | Nvidia 收購以色列 Mellanox (Nvidia acquires Mellanox) | hardware |
| T282 | 2021–2024 | Israel;United States | Nimbus 計畫與 Google 解僱抗議員工 (Project Nimbus and Google worker firings) | models |
| T284 | 2021–2024 | Lebanon;Syria;Bulgaria | 黎巴嫩敘利亞難民的資料標註工作 (Syrian refugees doing data annotation in Lebanon) | labor |
| T286 | 2021 | Egypt;Israel;Jordan;Saudi Arabia;Oman;United States | 「數位蘇伊士」：埃及海纜樞紐與 Google Blue-Raman 繞道計畫 (Egypt's "Digital Suez" and Google's Blue-Raman bypass) | hardware |
| T283 | 2022 | Morocco;China | 摩洛哥 Majorel 的 TikTok 內容審核員 (Majorel TikTok content moderators in Morocco) | labor |
| T114 | 2023–2025 | United Arab Emirates;United States | 阿聯 Jais 阿拉伯語大型語言模型 (Jais Arabic LLM) | data |
| T165 | 2023 | United Arab Emirates | 阿布達比 TII 開源 Falcon 40B (TII open-sources Falcon 40B) | models |
| T280 | 2023–2028 | Israel;United States | 以色列補助英特爾 Kiryat Gat 250 億美元晶圓廠 (Israel grants Intel $3.2bn for $25bn Kiryat Gat fab) | chips |
| T055 | 2024 | Yemen | 紅海海纜被貨輪錨拖斷 (Red Sea cables severed by Rubymar anchor) | hardware |
| T090 | 2024–2026 | United Arab Emirates | 阿布達比成立 AI 投資公司 MGX (Abu Dhabi launches MGX) | capital |
| T092 | 2024 | United Arab Emirates;United States;China | 微軟 15 億美元投資 G42，G42 撤出華為設備 (Microsoft invests $1.5bn in G42 as G42 drops Chinese suppliers) | capital |
| T287 | 2024 | Turkey | 土耳其人工智慧法草案送交國會 (Türkiye's draft Artificial Intelligence Law submitted to parliament) | governance |
| T290 | 2024–2026 | Iran;China;United States | Nvidia A800 訓練的中國衛星 AI 售予伊朗革命衛隊 (Nvidia A800-trained Chinese satellite AI sold to Iran's IRGC) | governance |
| T073 | 2025–2026 | United Arab Emirates;United States | 阿聯 Stargate UAE 與 5GW 美阿 AI 園區 (Stargate UAE and the 5GW UAE–US AI Campus) | datacenter |
| T096 | 2025–2026 | Saudi Arabia;United States | 沙烏地 PIF 成立 Humain (Saudi PIF launches Humain) | capital |
| T281 | 2025 | Saudi Arabia;United States | 沙烏地 Ma'aden 與 MP Materials 合作稀土供應鏈 (Ma'aden and MP Materials rare earth partnership) | materials |
| T285 | 2025–2026 | Western Sahara;Morocco | 摩洛哥在西撒哈拉 Dakhla 規劃 500MW 資料中心 (Morocco plans 500 MW data center in Dakhla, Western Sahara) | datacenter |
| T288 | 2025 | Qatar;United States | 卡達 Fanar 阿拉伯語生成式 AI 平台 (Qatar's Fanar Arabic-centric GenAI platform) | data |
| T289 | 2025–2030 | United Arab Emirates | 阿聯 AI 資料中心的用水上限 (Water as a hard limit on the UAE's AI buildout) | energy |
| T013 | 2026 | Qatar;South Korea;Iran | 伊朗攻擊卡達 Ras Laffan 造成氦氣斷供 (Iranian strikes on Ras Laffan disrupt Qatar's helium supply) | materials |
