# 第 4 組：模型與雲端（J）、消費與社會（K）、汰換與回收（L）、跨段治理（M）

## J 模型、雲端與應用

### J1 雲端平台
雲端平台把資料中心的算力切成小塊出租，是多數模型訓練和推論實際運作的地方。市場高度集中：Synergy Research 2025 年第三季數據顯示全球雲端基礎設施營收約 1,070 億美元，AWS 占 29%、Microsoft 20%、Google 13%，三家合計 63%；中國的阿里雲 4%、Oracle 3%，其他「新雲端」（neocloud）多半不到 1%（https://www.techtarget.com/searchcloudcomputing/news/366634757/The-big-three-grab-two-thirds-of-107B-cloud-market-in-Q3）。雲端業者也透過投資綁定模型公司，例如微軟 2023 年擴大投資 OpenAI，Azure 成為 OpenAI 的獨家雲端（https://blogs.microsoft.com/blog/2023/01/23/microsoftandopenaiextendpartnership/）。利益集中在美國三家雲端，以及能用低價取得算力的大客戶。其他國家多半向美國業者租用算力，或者像沙烏地、印度一樣由政府補貼自建（見 J5）。華為雲在本組沒有找到可核對的市佔數字。

### J2 基礎模型公司
基礎模型公司負責訓練大型語言模型和多模態模型。美國有 OpenAI、Anthropic、Google 等閉源業者，Meta 則走開放權重路線。中國業者在 2025 年快速追上：DeepSeek R1 在 2025 年 1 月以 MIT 授權公開，1 月 27 日輝達市值單日蒸發近 6,000 億美元（https://techcrunch.com/2025/01/27/nvidia-drops-600bn-off-its-market-cap-amid-the-rise-of-deepseek）。月之暗面在 2025 年 7 月公開 1 兆參數的 Kimi K2（https://huggingface.co/moonshotai/Kimi-K2-Instruct）。歐洲以法國 Mistral 為主，2025 年 9 月募得 17 億歐元，由 ASML 領投，估值 117 億歐元（https://mistral.ai/fr/news/mistral-ai-raises-1-7-b-to-accelerate-technological-progress-with-ai）。波灣國家則由政府研究院自研，例如阿聯 TII 在 2023 年開源 Falcon 40B。韓國 Naver 在 2021 年推出 HyperCLOVA，訓練資料約 97% 是韓語，2023 年再推出 HyperCLOVA X。訓練成本主要落在少數有資本和算力的企業與國家；拉美、非洲幾乎沒有自研的前沿模型。

### J3 開放權重與模型平台
開放權重是指公開模型參數，讓任何人都能下載、微調和部署。Meta 在 2023 年 7 月釋出可商用的 Llama 2，微軟、AWS、Hugging Face 都提供下載（https://about.fb.com/news/2023/07/llama-2/）。模型主要經由 Hugging Face 擴散：2025 年平台上的公開模型超過 200 萬個，過去一年中國模型占下載量 41%，已超過美國（https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）。阿里巴巴的 Qwen 在 Hugging Face 上有 151,448 個衍生模型，2026 年下載約 20 億次；阿里巴巴自報的累計下載超過 30 億次、衍生模型超過 30 萬個，兩者計算口徑不同（https://thenextweb.com/news/alibaba-qwen-downloads-hugging-face-open-models）。開放權重降低了小國和新創的門檻，台灣 TAIDE、東南亞 SEA-LION 都以 Llama、Gemma 為底層模型。不過底層模型仍由美中大企業決定，平台本身也集中在一家公司手上。

### J4 應用層：API、推論、企業導入與顧問
應用層把模型做成產品，賣給個人和企業，常見形式有 API、聊天介面、程式助理和 AI 代理。2022 年 11 月 30 日 ChatGPT 上線，開啟了消費端市場（https://openai.com/index/chatgpt/）。企業導入 AI 常需要顧問與系統整合商：Accenture 2025 會計年度的生成式 AI 新訂單達 59 億美元，約占總新訂單 806 億美元的 7%（https://www.sec.gov/Archives/edgar/data/1467373/000146737325000213/q4fy25earnings8-kexhibit.htm）。推論價格快速下降：GPT-3.5 等級模型的推論成本，在 2022 年 11 月到 2024 年 10 月間降了 280 倍以上（https://hai.stanford.edu/ai-index/2025-ai-index-report）。價值分散在模型公司、雲端業者和顧問業者之間。客服、翻譯等外包勞動受到的衝擊則見 K3。

### J5 主權 AI
「主權 AI」是指國家出資建置本國的算力、資料和模型，以減少對美中的依賴。印度在 2024 年 3 月通過 IndiaAI Mission，五年預算 10,372 crore 盧比，目標部署 1 萬顆以上 GPU（https://inc42.com/buzz/cabinet-approves-indiaai-mission-allocates-inr-10372-cr-to-spur-ai-innovation）。沙烏地公共投資基金在 2025 年 5 月成立 HUMAIN，計畫五年內以數十萬顆輝達 GPU 建置最高 500 MW 的算力（https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia）。歐盟到 2025 年 10 月已選出 19 座 AI 工廠，InvestAI 另規劃 200 億歐元建 AI 超級工廠（https://commission.europa.eu/topics/competitiveness/competitiveness-coordination-tool-projects/ai-gigafactories_en）。日本 2024 年起推動 GENIAC，台灣國科會則在 2024 年釋出 TAIDE-LX-7B（https://taipeitimes.com/News/taiwan/archives/2024/05/04/2003817360）。這些計畫的錢多半流向美國晶片商，本地模型也常建立在美國的開放權重上。法國的國家級主權 AI 計畫本組沒有查到可核對的資料，只收了 Mistral。

### J6 內容管制：中國生成式 AI 管理與備案
中國對生成式 AI 採取上線前審查。2023 年 8 月 15 日施行的《生成式人工智能服務管理暫行辦法》由網信辦等七個部門發布，要求具「輿論屬性或社會動員能力」的服務辦理備案並通過安全評估（https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm）。截至 2024 年底，共有 302 款生成式 AI 服務完成國家備案（其中 2024 年新增 238 款），另有 105 款應用在地方登記（https://www.cac.gov.cn/2025-01/08/c_1738034725920930.htm）。2025 年 9 月起又要求 AI 生成內容加上標識（見 M4）。結果是中國形成一個和境外隔開、由國內平台主導的模型市場，合規成本由業者負擔，內容邊界由國家決定。

## K 消費與社會

### K1 使用與普及
生成式 AI 普及得很快，但分布不均。ChatGPT 在 2025 年 10 月自報每週有 8 億用戶（https://techcrunch.com/2025/10/06/sam-altman-says-chatgpt-has-hit-800m-weekly-active-users/）。中國市場相對封閉，字節跳動的豆包在 2025 年 12 月日活躍用戶破 1 億（https://kr-asia.com/doubao-hits-100-million-daus-as-bytedance-extends-its-ai-lead）。微軟的 AI 擴散報告指出，2025 年下半年全球約六分之一人口使用生成式 AI；工作年齡人口的使用率，全球北方是 24.7%，全球南方是 14.1%，差距還在擴大。阿聯以 64.0% 居首（https://blogs.microsoft.com/on-the-issues/2026/01/08/global-ai-adoption-in-2025/）。Anthropic 2025 年 9 月以 Claude 使用量計算：以色列是依人口預期值的 7 倍，印度只有 0.27、奈及利亞 0.2（https://www.anthropic.com/research/anthropic-economic-index-september-2025-report）。史丹佛 AI Index 統計，2024 年有 78% 的組織使用 AI。三份資料的口徑不同，可以並列比較。

### K2 裝置：AI 手機、AI PC 與邊緣晶片
裝置端的 AI 把部分推論從雲端移到手機和電腦，主要靠晶片裡的 NPU（神經處理單元）。微軟在 2024 年 5 月推出 Copilot+ PC，規定 NPU 至少 40 TOPS，首批全部採用高通 Snapdragon X（45 TOPS）（https://www.qualcomm.com/news/releases/2024/05/snapdragon-x-series-is-the-exclusive-platform-to-power-the-next-）。台灣聯發科在 2024 年 5 月推出天璣 9300+，宣稱手機上可以跑 70 億參數模型，支援 Llama、Gemini Nano、通義千問、文心等模型（廠商數據）（https://www.mediatek.com/press-room/mediatek-boosts-flagship-smartphone-performance-with-dimensity-9300-soc）。Counterpoint 預估 2025 年生成式 AI 手機出貨超過 4 億支，約占全部的三分之一，主要由蘋果、三星主導（https://www.counterpointresearch.com/en/insights/genai-smartphone-shipments-to-exceed-400-million-in-2025-capturing-onethird-of-global-market）。利益落在晶片設計商（高通、聯發科、蘋果）和品牌商；換機潮也會加速電子廢棄物增加（見 L3）。

### K3 受衝擊的產業：客服、翻譯、插畫、教育
最先受衝擊的是可以遠距外包、以文字或圖像為產出的工作。菲律賓的 BPO（商業流程外包）約有 170 萬人，2023 年營收 355 億美元，約七成需求來自北美。IMF 2025 年將客服、電話行銷列為「高暴露、低互補」，也就是容易被取代的工作（https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025043-print-pdf.pdf.md）。不過產業協會自報 2025 年就業仍成長 4%，達 168 萬人（https://www.philstar.com/metro/2026/06/13/2534925/philippines-bpo-sector-grows-4-168m-despite-ai-fears），兩種說法可以並列。Duolingo 在 2023 年底裁減約 10% 約聘人員，部分原因是改用 AI 翻譯。中國遊戲插畫職缺據獵頭估計一年減少約七成（https://restofworld.org/2023/ai-image-china-video-game-layoffs/）。教育內容業者 Chegg 在 2025 年裁員約 45%。成本下降的好處由發包企業取得，風險則落在全球南方的外包勞工和接案者身上。印度 BPO 本組沒有找到可核對的資料。

### K4 內容與廣告：搜尋流量轉移與新聞業
搜尋引擎直接給出 AI 摘要以後，使用者點進原始網站的比例下降，內容網站的流量和廣告收入因此受到威脅。Pew 追蹤 2025 年 3 月的 68,879 次 Google 搜尋：出現 AI 摘要時，點擊一般連結的比例只有 8%，沒有摘要時是 15%，點擊摘要內連結的只有 1%（https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/）。Google 認為這項研究的方法有問題。Chegg 在 2025 年 2 月控告 Google，指 AI 摘要擷取它的內容、讓它失去導流（https://www.fortune.com/2025/02/26/chegg-google-ai-lawsuit）。利益從內容生產者移向搜尋與模型平台。新聞業和 AI 公司的授權協議屬第 3 組的範圍，這裡不重複。

### K5 落差與語言
使用 AI 的前提是能上網。ITU 估計 2025 年全球仍有 22 億人離線，其中 96% 在中低所得國家；高所得國家的上網率是 94%，低所得國家只有 23%（https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-Facts-and-Figures.aspx）。語言是另一道門檻，因為主流模型以英語資料為主。一些地區開始自建模型：AI Singapore 的 SEA-LION 涵蓋 11 種東南亞語言，以 MIT 授權開放（https://arxiv.org/abs/2504.05747）；南非 Lelapa AI 在 2024 年推出約 4 億參數的 InkubaLM，支援祖魯語、約魯巴語、史瓦希里語、科薩語、豪薩語，訓練算力由微軟贊助（https://huggingface.co/lelapa/InkubaLM-0.4B）。這些區域模型多半仍建立在美國的開放權重或捐贈的算力上。拉美的 LatamGPT 只找到官網，相關資料待查證。

## L 汰換、回收與廢棄

### L1 汰換與二手市場
AI 加速器更新很快，讓伺服器的汰換週期跟著縮短。Amazon 自 2025 年 1 月起，把部分伺服器和網路設備的使用年限從 6 年縮為 5 年，預估減少 2025 年營業利益約 7 億美元，並提前汰除部分設備（https://deepquarry.substack.com/p/amazon-revises-server-lifespan-amid）。另一方面，出口管制讓舊晶片在灰色市場裡延長壽命。路透 2025 年 7 月報導，中國約有十多家業者專門維修被禁運的 H100、A100，其中一家每月最多修 500 顆（https://www.bnnbloomberg.ca/business/2025/07/25/in-china-repair-demand-for-banned-nvidia-ai-chipsets-booms/）。雲端業者把汰換的成本攤進折舊；舊晶片則流向被管制、買不到新晶片的市場。

### L2 資產處置產業（ITAD）
ITAD（IT 資產處置）業者負責資料中心設備的資料抹除、拆解、翻新轉售和送交回收。Iron Mountain 在 2022 年初以 7.25 億美元取得 ITRenew 八成股權。ITRenew 向超大規模雲端業者收購汰役伺服器，翻新後以約半價轉售，年營收超過 4.15 億美元（https://www.networkworld.com/article/3645490/iron-mountain-acquires-itrenew-in-sustainability-move.html）。雲端業者也把這項工作收回自己做：微軟在 2023 年於華盛頓州 Quincy 和芝加哥新設兩座 Circular Center，2023 會計年度雲端伺服器與零件的再利用與回收率是 89.4%（https://blogs.microsoft.com/on-the-issues/2024/05/15/microsoft-environmental-sustainability-report-2024/）。這段產業主要在美國和歐洲；翻新零件流向哪些國家，本組沒有查到。

### L3 電子廢棄物流向
根據 2024 年全球電子廢棄物監測，2022 年全球產生 6,200 萬噸電子廢棄物，只有 22.3% 有紀錄地被正規回收，預估 2030 年會增加到 8,200 萬噸（https://unitar.org/about/news-stories/press/global-e-waste-monitor-2024-electronic-waste-rising-five-times-faster-documented-e-waste-recycling）。《自然計算科學》2024 年的論文估計，光是大型語言模型，到 2030 年就可能累計產生 120 萬到 500 萬噸電子廢棄物；延長設備使用與零件再利用可以減少約 42%（https://www.scientificamerican.com/article/generative-ai-could-generate-millions-more-tons-of-e-waste-by-2030/）。這些廢棄物的流向往往是從北方到南方。巴塞爾行動網絡 2025 年的報告指出，2023 年到 2025 年初，10 家美國公司出口了超過 1 萬櫃、價值超過 10 億美元的疑似電子廢棄物，主要運往馬來西亞（https://www.pbs.org/newshour/world/discarded-electronics-from-u-s-causing-e-waste-tsunami-in-southeast-asia-watchdog-says）。馬來西亞在 2024 年到 2025 年 2 月間查扣約 38 億令吉的電子廢棄物、逮捕 538 人；泰國在 2025 年 6 月把禁止進口的品項擴大到 463 項。西非的情況可以參考 S1-T057 Agbogbloshie。

### L4 回收與城市採礦
「城市採礦」是指從廢棄電子產品中回收金、銀、銅、稀土等材料。高階冶煉回收集中在少數業者：比利時 Umicore 在 2015 年宣布把霍博肯廠的處理量從每年 35 萬噸擴大到 50 萬噸，可回收 17 種金屬（https://www.umicore.com/en/media/newsroom/hoboken-expansion/）。日本在東京奧運從 78,985 噸舊電子產品中提煉金屬，製成約 5,000 面獎牌（https://www.tokyoupdates.metro.tokyo.lg.jp/en/post-277/）。稀土磁鐵回收剛起步：電子廢棄物回收只能滿足約 1% 的稀土需求（2022，見 L3 的監測報告）；英國伯明罕在 2026 年 1 月啟用以氫處理法回收硬碟等產品磁鐵的工廠，單班年產約 100 噸（https://www.birmingham.ac.uk/news/2026/world-leading-rare-earth-magnet-recycling-facility-launches-in-west-midlands）。電池回收業者 Redwood 在 2025 年用 805 組退役電動車電池，為 AI 資料中心供電（63 MWh）。回收產能主要在歐美日，原料和非正規拆解則多在南方國家。

## M 跨段治理

### M1 半導體補貼
各國以補貼和租稅優惠爭取晶片產能。美國晶片法案見 S3-T155。歐盟晶片法案在 2023 年 9 月 21 日生效，目標是動員超過 430 億歐元的投資（https://digital-strategy.ec.europa.eu/en/factpages/chips-act）。中國的「大基金」三期在 2024 年 5 月成立，註冊資本 3,440 億人民幣（https://thestar.com.my/business/business-news/2024/05/27/china-sets-up-third-fund-with-us475bil-to-boost-semiconductor-sector）。日本在 2024 年 11 月宣布到 2030 年投入 10 兆日圓，重點包括 Rapidus（https://www.silicon.co.uk/e-regulation/japan-chip-subsidies-588219）。韓國在 2025 年 2 月提高半導體投資的抵稅率，大企業從 15% 提高到 20%（https://view.asiae.co.kr/en/article/2025022715351457043）。印度在 2024 年核准塔塔與台灣力積電合作的 Dholera 晶圓廠，投資 91,000 crore 盧比，政府負擔約一半（https://inc42.com/?p=445693）。補貼由各國納稅人負擔，產能則集中到少數國家和企業。

### M2 AI 擴散規則、產業政策與關稅
美國以出口規則決定哪些國家能取得 AI 算力。拜登政府在 2025 年 1 月 15 日公布 AI 擴散規則，把國家分成三級，限制 AI 晶片的出口；川普政府在 5 月 13 日、生效之前撤銷這項規則（https://www.bis.gov/press-release/department-commerce-announces-rescission-biden-era-artificial-intelligence-diffusion-rule-strengthens），之後改以雙邊交易處理，例如和沙烏地的 HUMAIN 合作（見 J5）。2025 年 7 月的美國 AI 行動計畫有三大支柱，其中之一是「向盟友出口美國 AI」（https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf）。2025 年 4 月，商務部依 232 條款對半導體及製造設備的進口展開國安調查，為課徵關稅鋪路（https://www.federalregister.gov/api/v1/documents/2025-06591.json）。這類規則的成本主要由第三國和出口晶片的國家（台、韓、日）承擔。2022 年起的先進運算出口管制見 S3-T159，礦產出口管制由第 1 組收錄。

### M3 關鍵礦產聯盟
已開發國家以聯盟和協議確保 AI 和能源轉型需要的礦產。美國在 2022 年 6 月發起礦產安全夥伴關係，成員包括澳洲、加拿大、日本、韓國、歐盟等（https://www.iea.org/policies/16066-minerals-security-partnership）。歐盟關鍵原物料法在 2024 年通過，設定 2030 年的目標：本地開採至少 10%、本地加工至少 40%、回收至少 25%，而且單一第三國的供應不得超過 65%（https://single-market-economy.ec.europa.eu/sectors/raw-materials/areas-specific-interest/critical-raw-materials/critical-raw-materials-act_en）。2025 年 4 月 30 日，美國和烏克蘭簽署礦產協議，成立重建投資基金（https://home.treasury.gov/news/press-releases/sb0126）。同年 6 月，G7 通過關鍵礦產行動計畫，要以標準和可追溯性建立市場（https://www.pm.gc.ca/en/news/statements/2025/06/17/g7-critical-minerals-action-plan）。這些聯盟的主導者是消費國；資源國能分到多少利益，要看能力建設和開發融資的承諾能不能落實。

### M4 AI 法
各國的 AI 規範大致分成幾種模式。歐盟 AI 法見 S3-T162。韓國 AI 基本法在 2024 年 12 月通過，2026 年 1 月 22 日施行，規範「高影響 AI」並要求標示生成式 AI 的產出，境外業者必須指定在韓國的代表（https://fpf.org/blog/south-koreas-new-ai-framework-act-a-balancing-act-between-innovation-and-regulation/）。中國以分段式規則管理：先有 2023 年的暫行辦法和備案制度，2025 年 9 月 1 日又施行 AI 生成內容標識辦法（https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm）。美國沒有聯邦層級的 AI 法，由州法補上：加州 SB 53 在 2025 年 9 月簽署，要求前沿模型開發者公開安全框架、通報重大事件（https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/）。國際層級有 2023 年的 G7 廣島 AI 進程和 2024 年 3 月的聯合國大會首份 AI 決議（https://news.un.org/en/story/2024/03/1147831）。2025 年聯合國設立 AI 科學小組一事，本組沒有打開可核對的官方頁面，待查證。

### M5 電子廢棄物規範
巴塞爾公約的電子廢棄物修正案在 2022 年 6 月通過、2025 年 1 月 1 日生效。修正後，非有害的電子廢棄物跨境運送也必須事先取得進口國同意（https://www.basel.int/Implementation/Ewaste/EwasteAmendments/Overview/tabid/9266/Default.aspx）。歐盟的 WEEE 指令在 2003 年生效、2012 年改版，建立生產者延伸責任制度；執委會在 2025 年 7 月發布評估，再決定是否修法（https://environment.ec.europa.eu/topics/waste-and-recycling/waste-electrical-and-electronic-equipment-weee_en）。規則雖然收緊，L3 的案例顯示，以假申報方式把電子廢棄物運往東南亞的情況在 2025 年仍然大量存在。巴塞爾公約本身見 S1-T245。
