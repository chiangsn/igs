import csv, sys
out = sys.argv[1]
H = ["id","year_start","year_end","region","country","lat","lon","name","type","issue","actors","outcome","linked_ids","sources"]
R = []
def e(ys,ye,reg,cty,lat,lon,name,typ,issue,actors,outcome,linked,src):
    R.append([ys,ye,reg,cty,f"{lat:.2f}",f"{lon:.2f}",name,typ,issue,actors,outcome,linked,src])

NA="North America"; EA="East Asia"; EU="Europe"; GL="Global"; SEA="Southeast Asia"; SA="South Asia"; ME="Middle East & North Africa"; AF="Sub-Saharan Africa"

# ---------- J models ----------
e(2025,2025,GL,"United States",47.61,-122.33,"雲端基礎設施市場三強集中 (Big three hold 63% of cloud infrastructure market, Q3 2025)","other","models;cloud;market concentration;aws;azure;google cloud",
  "Amazon Web Services；Microsoft Azure；Google Cloud；阿里雲；Oracle；Synergy Research Group",
  "Synergy Research 2025 年第三季數據：全球雲端基礎設施服務營收約 1,070 億美元，AWS 29%、Microsoft 20%、Google 13%，三強合計 63%；阿里雲 4%、Oracle 3%。生成式 AI 的訓練與推論算力多數透過少數美國雲端業者出租，價值集中在雲端層。","",
  "https://www.techtarget.com/searchcloudcomputing/news/366634757/The-big-three-grab-two-thirds-of-107B-cloud-market-in-Q3")
e(2023,2023,NA,"United States",47.67,-122.12,"微軟擴大投資 OpenAI 並由 Azure 獨家供應算力 (Microsoft–OpenAI partnership extension)","other","models;cloud;openai;microsoft;compute",
  "Microsoft；OpenAI",
  "2023 年 1 月 23 日微軟宣布對 OpenAI 進行多年、數十億美元的第三階段投資（前兩階段 2019、2021），Azure 成為 OpenAI 研究、產品與 API 的獨家雲端供應商。模型公司與雲端業者以「投資換算力」綁定，形成閉源模型的主要商業結構。","",
  "https://blogs.microsoft.com/blog/2023/01/23/microsoftandopenaiextendpartnership/")
e(2025,2025,EA,"China; United States",30.27,120.16,"DeepSeek R1 開放權重發布與輝達股價重挫 (DeepSeek-R1 release and Nvidia sell-off)","technology","models;open weights;china;export controls;nvidia",
  "DeepSeek（深度求索）；Nvidia；美國投資人",
  "2025 年 1 月 DeepSeek 以 MIT 授權公開 R1 權重並蒸餾出以 Qwen、Llama 為底的 6 個小模型；1 月 27 日輝達股價單日下跌 16.9%，市值蒸發近 6,000 億美元。顯示在出口管制下，中國業者以較少算力做出接近前沿的模型，動搖「算力=護城河」的市場預期。","S3-T159",
  "https://github.com/deepseek-ai/DeepSeek-R1 ; https://techcrunch.com/2025/01/27/nvidia-drops-600bn-off-its-market-cap-amid-the-rise-of-deepseek")
e(2025,2025,EU,"France; Netherlands",48.86,2.35,"ASML 領投 Mistral AI C 輪 (ASML leads Mistral AI Series C)","other","models;europe;mistral;asml;sovereign ai",
  "Mistral AI；ASML；Nvidia；Bpifrance",
  "2025 年 9 月 9 日 Mistral AI 完成 17 億歐元 C 輪募資，由荷蘭 ASML 領投（約 13 億歐元），投後估值 117 億歐元。歐洲唯一規模較大的基礎模型公司，由歐洲半導體設備龍頭出資，被視為降低對美中模型依賴的布局。","S3-T161",
  "https://mistral.ai/fr/news/mistral-ai-raises-1-7-b-to-accelerate-technological-progress-with-ai")
e(2023,2023,ME,"United Arab Emirates",24.45,54.38,"阿布達比 TII 開源 Falcon 40B (TII open-sources Falcon 40B)","technology","models;open weights;uae;gulf",
  "阿布達比科技創新研究院（TII）",
  "2023 年 5 月 25 日阿布達比政府所屬的 TII 將 400 億參數、以一兆 token 訓練的 Falcon 40B 開放研究與商業使用，並釋出 RefinedWeb 資料集。波灣國家以國家研究機構切入基礎模型，是美中以外少數自研大型模型的案例。","",
  "https://www.mediaoffice.abudhabi/en/technology/technology-innovation-institute-launches-open-source-falcon-40b-almodel-for-research-and-commercial-use/")
e(2025,2025,EA,"China",39.90,116.41,"月之暗面開放 Kimi K2 權重 (Moonshot AI releases Kimi K2 open weights)","technology","models;open weights;china;agents",
  "月之暗面（Moonshot AI）",
  "Moonshot AI 於 2025 年 7 月在 Hugging Face 公開 Kimi K2（混合專家架構，總參數 1 兆、每 token 啟用 320 億），採修改版 MIT 授權，主打代理（agentic）能力。代表 2025 年中國新創接連以開放權重競爭國際開發者。","",
  "https://huggingface.co/moonshotai/Kimi-K2-Instruct")
e(2021,2023,EA,"South Korea",37.36,127.11,"Naver HyperCLOVA 與 HyperCLOVA X 韓語大模型 (Naver HyperCLOVA / HyperCLOVA X)","technology","models;korea;sovereign ai;language",
  "Naver；Naver Cloud",
  "2021 年 5 月 Naver 發表 2,040 億參數、約 97% 為韓語資料的 HyperCLOVA；2023 年推出 HyperCLOVA X，訓練資料韓語、多語、程式碼約各占三分之一，並以「AI 主權」（本地資料、基礎設施、人力）為訴求。日韓以本國平台企業自建模型的代表。","",
  "https://www.navercorp.com/en/media/pressReleasesDetail?seq=30588 ; https://clova.ai/en/tech-blog/introducing-hyperclova-x-our-state-of-the-art-ai-models-optimized-for-the-korean-language")
e(2023,2023,NA,"United States",37.45,-122.18,"Meta 釋出可商用的 Llama 2 (Meta releases Llama 2 for commercial use)","technology","models;open weights;meta;microsoft",
  "Meta；Microsoft；AWS；Hugging Face",
  "2023 年 7 月 18 日 Meta 免費釋出 Llama 2 權重供研究與商業使用，微軟為優先合作夥伴（Azure 模型目錄、Windows 本機執行），AWS 與 Hugging Face 亦提供。開放權重模型自此成為各國衍生模型（如台灣 TAIDE、東南亞 SEA-LION）的底座。","",
  "https://about.fb.com/news/2023/07/llama-2/")
e(2025,2026,GL,"China; United States",40.71,-74.01,"Hugging Face 模型破 200 萬、中國模型下載居首 (Hugging Face passes 2M models; Chinese models lead downloads)","other","models;open weights;hugging face;china;diffusion",
  "Hugging Face；阿里巴巴；DeepSeek；Meta",
  "Hugging Face 2026 春季報告：2025 年平台公開模型逾 200 萬、資料集逾 50 萬；過去一年中國模型占下載量 41%，月下載與總下載皆超越美國。模型擴散的平台層由一家公司掌握，但下載主力已轉向中國開放權重模型。","",
  "https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026")
e(2025,2026,EA,"China",30.27,120.16,"通義千問成為衍生最多的開放模型家族 (Qwen becomes most-derived open model family)","technology","models;open weights;qwen;alibaba;china",
  "阿里巴巴（Alibaba Cloud）；Hugging Face",
  "Hugging Face 統計 Qwen 系列 2026 年下載約 20.45 億次、平台上衍生模型 151,448 個（為 Meta 全部的 2.6 倍）；阿里巴巴自稱累計下載逾 30 億、衍生逾 30 萬（含 ModelScope），兩者口徑不同。中國模型成為全球開發者微調的主要底座。","",
  "https://thenextweb.com/news/alibaba-qwen-downloads-hugging-face-open-models ; https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026")
e(2022,2022,NA,"United States",37.77,-122.42,"ChatGPT 研究預覽上線 (Launch of ChatGPT research preview)","technology","models;applications;openai;chatbot",
  "OpenAI",
  "2022 年 11 月 30 日 OpenAI 推出 ChatGPT 研究預覽，以對話介面讓一般大眾直接使用大型語言模型，開啟生成式 AI 的消費應用浪潮與後續各國模型競賽。","",
  "https://openai.com/index/chatgpt/")
e(2025,2025,GL,"Ireland; United States",53.35,-6.26,"Accenture 生成式 AI 訂單達 59 億美元 (Accenture GenAI bookings reach $5.9B in FY2025)","other","models;applications;consulting;system integration",
  "Accenture",
  "Accenture 2025 會計年度（至 2025 年 8 月 31 日）生成式 AI 新訂單 59 億美元，總新訂單 806 億美元。企業導入 AI 的價值有一部分流向顧問與系統整合商，而非只到模型公司。","",
  "https://www.sec.gov/Archives/edgar/data/1467373/000146737325000213/q4fy25earnings8-kexhibit.htm")
e(2024,2026,SA,"India",28.61,77.21,"印度 IndiaAI Mission 獲內閣通過 (IndiaAI Mission approved)","program","models;sovereign ai;india;compute",
  "印度聯邦內閣；電子資訊科技部（MeitY）；IndiaAI 獨立事業部",
  "2024 年 3 月 7 日印度內閣通過 IndiaAI Mission，五年預算 10,372 crore 盧比（約 1,037 億盧比），計畫以公私協力部署 1 萬顆以上 GPU，並涵蓋資料集平台、新創融資等。印度以政府補貼算力支持本土模型。","",
  "https://inc42.com/buzz/cabinet-approves-indiaai-mission-allocates-inr-10372-cr-to-spur-ai-innovation")
e(2025,2026,ME,"Saudi Arabia; United States",24.71,46.68,"沙烏地 PIF 成立 HUMAIN 並與輝達合作 (Saudi PIF launches HUMAIN with Nvidia)","institution","models;sovereign ai;saudi arabia;gulf;compute",
  "沙烏地公共投資基金（PIF）；HUMAIN；Nvidia；AMD；AWS",
  "2025 年 5 月 13 日輝達宣布與 PIF 子公司 HUMAIN 合作，五年內以數十萬顆 GPU 建置最高 500 MW 的 AI 工廠，首期為 1.8 萬顆 GB300 級系統。波灣產油國以主權基金購買美國晶片，打造國家 AI 基礎設施。","",
  "https://nvidianews.nvidia.com/news/humain-and-nvidia-announce-strategic-partnership-to-build-ai-factories-of-the-future-in-saudi-arabia")
e(2024,2026,EU,"Czechia; Lithuania; Netherlands; Poland; Romania; Spain",49.61,6.13,"歐盟 AI 工廠與 AI 超級工廠計畫 (EU AI Factories and AI Gigafactories)","program","models;sovereign ai;europe;compute;eurohpc",
  "歐盟執委會；EuroHPC 聯合執行體；歐洲投資銀行",
  "EuroHPC 自 2024 年 12 月起分三輪選出 19 座 AI 工廠（2025 年 10 月新增捷克、立陶宛、荷蘭、波蘭、羅馬尼亞、西班牙）；2025 年 2 月宣布 InvestAI，其中 200 億歐元用於 AI 超級工廠，非正式徵件收到 16 國 60 個地點的 77 件提案，2027 年動工首座。","",
  "https://www.eurohpc-ju.europa.eu/eurohpc-ju-selects-six-additional-ai-factories-expand-europes-ai-capabilities-2025-10-10_en ; https://commission.europa.eu/topics/competitiveness/competitiveness-coordination-tool-projects/ai-gigafactories_en")
e(2024,2026,EA,"Japan",35.68,139.69,"日本經產省 GENIAC 生成式 AI 加速計畫 (METI GENIAC program)","program","models;sovereign ai;japan;compute",
  "經濟產業省（METI）；新能源產業技術綜合開發機構（NEDO）",
  "2024 年 2 月起 METI 與 NEDO 推動 GENIAC，替國內基礎模型開發者採購 GPU 算力、建置資料集並媒合使用企業，後續擴及機器人基礎模型與製造業資料。日本以政府代購算力方式扶植本土模型。（啟動年份依 METI 2024 年新聞稿，原頁被擋，待查證）","",
  "https://geniac.meti.go.jp/english/ ; https://oecd.ai/en/dashboards/policy-initiatives/geniac")
e(2023,2026,EA,"Taiwan; United States",25.03,121.57,"台灣 TAIDE 可信任生成式 AI 對話引擎 (Taiwan TAIDE model)","program","models;sovereign ai;taiwan;language",
  "國家科學及技術委員會；國網中心等研究機構；Meta（底層模型）",
  "國科會 2023 年 4 月啟動 TAIDE，2024 年 4 月 15 日釋出以 Meta Llama 2 為底的 TAIDE-LX-7B 供商用，兩週下載逾 6,000 次。以繁體中文與台灣在地文化資料微調外國開放模型，說明「主權 AI」常依賴美國模型底座。","",
  "https://taipeitimes.com/News/taiwan/archives/2024/05/04/2003817360")
e(2023,2023,EA,"China",39.90,116.41,"中國《生成式人工智慧服務管理暫行辦法》施行 (China's Interim Measures for Generative AI Services)","policy","models;content control;china;governance;registration",
  "國家互聯網信息辦公室；國家發改委；教育部；科技部；工信部；公安部；廣電總局",
  "七部門 2023 年 7 月 10 日簽署、8 月 15 日施行，要求具輿論屬性或社會動員能力的生成式 AI 服務辦理演算法備案與安全評估，內容須符合社會主義核心價值觀。中國模型上線須先通過國家內容審查。","",
  "https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm")
e(2024,2024,EA,"China",39.90,116.41,"中國生成式 AI 服務備案累計 302 款 (302 generative AI services filed with CAC by end-2024)","policy","models;content control;china;registration",
  "國家互聯網信息辦公室",
  "網信辦 2025 年 1 月 8 日公告：截至 2024 年 12 月 31 日共 302 款生成式 AI 服務完成國家備案（其中 2024 年新增 238 款），另有 105 款透過 API 呼叫已備案模型的應用在地方網信辦登記。備案制度讓國家能掌握並篩選上市模型。","",
  "https://www.cac.gov.cn/2025-01/08/c_1738034725920930.htm")

# ---------- K consumer ----------
e(2025,2025,GL,"United States",37.77,-122.42,"ChatGPT 每週活躍用戶達 8 億 (ChatGPT reaches 800M weekly users)","other","consumer;adoption;openai;chatbot",
  "OpenAI",
  "2025 年 10 月 6 日 OpenAI 開發者大會宣布 ChatGPT 每週用戶 8 億（3 月底 5 億、8 月 7 億），400 萬開發者、API 每分鐘處理逾 60 億 token。數字為公司自報。","",
  "https://techcrunch.com/2025/10/06/sam-altman-says-chatgpt-has-hit-800m-weekly-active-users/")
e(2025,2025,EA,"China",39.90,116.41,"字節跳動豆包日活破億 (ByteDance Doubao exceeds 100M DAU)","other","consumer;adoption;china;bytedance;chatbot",
  "字節跳動；36Kr",
  "2025 年 12 月 36Kr 引述多方消息，豆包日活躍用戶突破 1 億，為中國最大的 AI 聊天應用。中國因境外服務受限，形成以國內平台為主的獨立消費市場。","",
  "https://kr-asia.com/doubao-hits-100-million-daus-as-bytedance-extends-its-ai-lead")
e(2025,2026,GL,"United Arab Emirates; Singapore; United States",24.45,54.38,"微軟 AI 擴散報告：南北差距擴大 (Microsoft AI Diffusion Report: widening North–South gap)","publication","consumer;adoption;digital divide;global south",
  "Microsoft AI Economy Institute",
  "2025 下半年全球約六分之一人口使用生成式 AI；工作年齡人口使用率全球北方 24.7%、全球南方 14.1%，北方成長近兩倍快。阿聯 64.0%、新加坡 60.9% 居前，美國 28.3% 排第 24。DeepSeek 在非洲、中國、俄羅斯、伊朗等地較普及。","",
  "https://blogs.microsoft.com/on-the-issues/2026/01/08/global-ai-adoption-in-2025/")
e(2025,2025,GL,"Israel; Singapore; India; Nigeria; United States",37.77,-122.42,"Anthropic 經濟指數：使用率與所得高度相關 (Anthropic Economic Index geographic report)","publication","consumer;adoption;inequality;income",
  "Anthropic",
  "2025 年 9 月報告以 Claude.ai 使用量對照工作年齡人口：以色列 7.0、新加坡 4.57、澳洲 4.10 倍於預期；印尼 0.36、印度 0.27、奈及利亞 0.2。人均 GDP 每高 1%，使用量約高 0.7%。僅涵蓋單一服務。","",
  "https://www.anthropic.com/research/anthropic-economic-index-september-2025-report")
e(2024,2025,GL,"United States; China",37.43,-122.17,"史丹佛 AI Index 2025：企業採用率 78% (Stanford AI Index 2025)","publication","consumer;adoption;investment;business",
  "Stanford HAI",
  "2024 年 78% 受訪組織使用 AI（前一年 55%）；美國私人 AI 投資 1,091 億美元，約中國 93 億的 12 倍；GPT-3.5 等級推論成本 2022–2024 年下降逾 280 倍。成本下降推動普及，但資本仍高度集中於美國。","",
  "https://hai.stanford.edu/ai-index/2025-ai-index-report")
e(2024,2024,NA,"United States",47.67,-122.12,"微軟推出 Copilot+ PC (Microsoft launches Copilot+ PCs)","technology","consumer;devices;ai pc;npu;qualcomm",
  "Microsoft；Qualcomm；Acer；ASUS；Dell；HP；Lenovo；Samsung",
  "2024 年 5 月 20 日首波 20 多款 Copilot+ PC 發表，微軟要求 NPU 至少 40 TOPS，首批全採高通 Snapdragon X（NPU 45 TOPS）。AI 推論部分移到終端裝置，帶動 PC 汰換需求。","",
  "https://www.qualcomm.com/news/releases/2024/05/snapdragon-x-series-is-the-exclusive-platform-to-power-the-next-")
e(2023,2024,EA,"Taiwan",24.80,120.97,"聯發科天璣 9300 系列主打端側生成式 AI (MediaTek Dimensity 9300 on-device GenAI)","technology","consumer;devices;edge ai;mediatek;smartphone",
  "聯發科（MediaTek）；Meta；Google；阿里雲；百度",
  "聯發科 2023 年天璣 9300、2024 年 5 月天璣 9300+ 宣稱手機端可跑 10–330 億參數模型，7B 模型每秒 22 token（廠商數據），支援 Llama、Gemini Nano、通義千問、文心等。台灣手機晶片商成為中美模型進入安卓手機的硬體通道。","",
  "https://www.mediatek.com/press-room/mediatek-boosts-flagship-smartphone-performance-with-dimensity-9300-soc")
e(2025,2025,GL,"United States; South Korea; China",22.32,114.17,"生成式 AI 手機占出貨三分之一 (GenAI smartphones to reach one-third of shipments)","other","consumer;devices;smartphone;market",
  "Counterpoint Research；Apple；Samsung；小米；OPPO；vivo；榮耀",
  "Counterpoint 2025 年 3 月預估 2025 年生成式 AI 手機出貨逾 4 億支、約占三分之一（2024 年約五分之一），蘋果與三星主導高階，中國品牌預計 2026–27 年帶動普及。","",
  "https://www.counterpointresearch.com/en/insights/genai-smartphone-shipments-to-exceed-400-million-in-2025-capturing-onethird-of-global-market")
e(2025,2025,SEA,"Philippines; United States",14.60,120.98,"IMF：菲律賓客服外包工作高度暴露於 AI (IMF: Philippine BPO highly exposed to AI)","publication","consumer;labor;bpo;call center;philippines",
  "國際貨幣基金（IMF）；菲律賓 BPO 業者",
  "IMF 2025 年工作論文：菲律賓約三分之一職業高度暴露於 AI，14% 工作有被取代風險；BPO 屬「高暴露、低互補」，約 170 萬人、2023 年營收 355 億美元，約七成需求來自北美。美國企業導入 AI 的衝擊會傳到海外客服據點。","",
  "https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025043-print-pdf.pdf.md")
e(2025,2026,SEA,"Philippines",10.32,123.89,"菲律賓客服業 2025 年仍增至 168 萬人 (Philippine CX-BPM workforce grows to 1.68M in 2025)","other","consumer;labor;bpo;philippines",
  "菲律賓顧客體驗協會（CXAP）",
  "CXAP 2026 年 6 月公布：2025 年客服與 BPM 從業人數成長 4% 至 168 萬、營收 339 億美元；業者稱 AI 以輔助為主，並出現 AI 訓練師等新職位。產業自報數據，與 IMF 的風險評估並列參考。","",
  "https://www.philstar.com/metro/2026/06/13/2534925/philippines-bpo-sector-grows-4-168m-despite-ai-fears")
e(2023,2024,NA,"United States",40.44,-79.99,"Duolingo 以 AI 取代部分翻譯約聘人員 (Duolingo cuts contractors amid AI shift)","other","consumer;labor;translation;contractors",
  "Duolingo；約聘翻譯與內容人員",
  "Duolingo 2023 年底結束約 10% 約聘人員合約，公司承認部分原因是 AI（以 GPT-4 翻譯句子），留下的人員多改為審核 AI 產出。翻譯與內容約聘工作是最早受衝擊的知識勞動之一。","",
  "https://techcrunch.com/2024/01/09/duolingo-cut-10-of-its-contractor-workforce-as-the-company-embraces-ai")
e(2023,2023,EA,"China",29.56,106.55,"中國遊戲插畫師工作因 AI 繪圖銳減 (China's game illustrators lose work to AI image generators)","other","consumer;labor;illustration;games;china",
  "中國遊戲公司；網易；騰訊；自由接案插畫師",
  "Rest of World 2023 年 4 月報導：杭州獵頭估計一年內插畫職缺下降約七成（也受監管與景氣影響）；重慶一工作室 15 名角色設計師裁 5 人；接案費降至原本約十分之一。","",
  "https://restofworld.org/2023/ai-image-china-video-game-layoffs/")
e(2025,2025,NA,"United States",38.90,-77.04,"Pew：出現 AI 摘要時搜尋點擊減半 (Pew: Google users click less when AI summaries appear)","publication","consumer;search;news;publishers;traffic",
  "Pew Research Center；Google",
  "Pew 追蹤 900 名美國成人 2025 年 3 月的 68,879 次 Google 搜尋：出現 AI 摘要時點擊一般結果的比例 8%，沒有時 15%；點擊摘要內連結僅 1%。Google 稱方法有瑕疵。新聞與內容網站流量與廣告收入受威脅。","",
  "https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/")
e(2025,2025,NA,"United States",37.35,-121.96,"Chegg 控告 Google AI 摘要並大幅裁員 (Chegg sues Google over AI Overviews, cuts 45% of staff)","lawsuit","consumer;education;search;publishers;labor",
  "Chegg；Google",
  "線上解題業者 Chegg 2025 年 2 月控告 Google 的 AI 摘要擷取其內容、減少導流；10 月宣布裁員約 45%（388 人），理由是學生改用生成式 AI 及 Google 導流下滑。教育內容業是生成式 AI 直接替代的案例。","",
  "https://www.fortune.com/2025/02/26/chegg-google-ai-lawsuit ; https://fortune.com/2025/10/28/chegg-layoffs-ceo-dan-rosensweig-poster-child-ai-slashing-staff-shares/")
e(2023,2025,SEA,"Singapore",1.35,103.82,"AI Singapore 推出東南亞語言模型 SEA-LION (AI Singapore's SEA-LION)","technology","consumer;language;southeast asia;open weights",
  "AI Singapore；Google DeepMind；Meta；GoTo",
  "SEA-LION 涵蓋英、中、印尼、越、馬來、泰、緬、寮、菲、坦米爾、高棉 11 種語言，v3 以 Llama 3.1、Gemma 2 為底並以 MIT 授權釋出（論文 2025 年 4 月）。以區域語言補足英語中心模型的落差。","",
  "https://arxiv.org/abs/2504.05747")
e(2024,2024,AF,"South Africa",-26.20,28.05,"Lelapa AI 發布非洲語言小模型 InkubaLM (Lelapa AI releases InkubaLM)","technology","consumer;language;africa;small models",
  "Lelapa AI；Microsoft AI for Good（算力贊助）",
  "南非新創 Lelapa AI 2024 年發布約 4 億參數的 InkubaLM，涵蓋祖魯語、約魯巴語、史瓦希里語、科薩語、豪薩語，以 CC BY-NC 4.0 授權。低資源語言靠小模型與外部算力贊助起步。","",
  "https://huggingface.co/lelapa/InkubaLM-0.4B")
e(2025,2025,GL,"",46.20,6.14,"ITU：全球仍有 22 億人離線 (ITU Facts and Figures 2025: 2.2 billion offline)","publication","consumer;digital divide;connectivity",
  "國際電信聯盟（ITU）",
  "ITU 2025 年 11 月：全球 74%（約 60 億人）上網，仍有 22 億人離線，其中 96% 在中低所得國家；高所得國上網率 94%、低所得國 23%。連網落差是生成式 AI 使用落差的前提。","",
  "https://www.itu.int/en/mediacentre/Pages/PR-2025-11-17-Facts-and-Figures.aspx")

# ---------- L waste ----------
e(2025,2025,NA,"United States",47.61,-122.33,"Amazon 將部分伺服器折舊年限由 6 年縮為 5 年 (Amazon shortens server useful life)","other","waste;hardware lifecycle;depreciation;servers",
  "Amazon",
  "Amazon 自 2025 年 1 月 1 日起將部分伺服器與網路設備的使用年限縮短一年（6 年→5 年），預估減少 2025 年營業利益約 7 億美元，並提前汰除部分設備（2024 年第四季加速折舊 9.2 億美元）。AI 硬體更新加快，汰換週期縮短。","",
  "https://deepquarry.substack.com/p/amazon-revises-server-lifespan-amid")
e(2025,2025,EA,"China; United States",22.54,114.06,"深圳 GPU 維修業因禁運晶片需求興起 (Shenzhen repair shops for banned Nvidia GPUs)","other","waste;second-hand;gpu;repair;export controls",
  "深圳維修業者；Nvidia",
  "路透 2025 年 7 月報導：中國約十多家業者提供被禁運的 H100、A100 維修，一家每月最多修 500 顆、收費 1–2 萬人民幣。出口管制使舊晶片在灰色市場延長壽命、反覆轉手。","S3-T159",
  "https://www.bnnbloomberg.ca/business/2025/07/25/in-china-repair-demand-for-banned-nvidia-ai-chipsets-booms/")
e(2021,2022,NA,"United States",42.36,-71.06,"Iron Mountain 收購資料中心汰役商 ITRenew (Iron Mountain acquires ITRenew)","other","waste;itad;data center decommissioning;refurbishment",
  "Iron Mountain；ITRenew；ZMC",
  "2021 年 12 月宣布、2022 年初完成：以 7.25 億美元現金取得 ITRenew 八成股權（全額估值至少 9.25 億）。ITRenew 向超大規模雲端業者收購汰役伺服器、翻新後約半價轉售，年營收逾 4.15 億美元。IT 資產處置（ITAD）成為資料中心的下游產業。","",
  "https://www.networkworld.com/article/3645490/iron-mountain-acquires-itrenew-in-sustainability-move.html")
e(2023,2023,NA,"United States",47.23,-119.85,"微軟擴設雲端硬體循環中心 (Microsoft opens new Circular Centers)","program","waste;itad;reuse;cloud hardware",
  "Microsoft",
  "微軟 2024 年永續報告：2023 年在華盛頓州 Quincy 與芝加哥新設兩座 Circular Center，2023 會計年度雲端伺服器與零件再利用與回收率 89.4%。雲端業者把汰役處理內部化。","",
  "https://blogs.microsoft.com/on-the-issues/2024/05/15/microsoft-environmental-sustainability-report-2024/")
e(2024,2024,GL,"",46.20,6.14,"全球電子廢棄物監測 2024 (Global E-waste Monitor 2024)","publication","waste;e-waste;statistics;recycling",
  "ITU；UNITAR SCYCLE；UNEP",
  "2022 年全球產生 6,200 萬噸電子廢棄物（人均 7.8 公斤，較 2010 年增 82%），僅 22.3% 有紀錄地正規回收；2030 年預估 8,200 萬噸、回收率降至約 20%；電子廢棄物回收只滿足約 1% 稀土需求。","S1-T057",
  "https://unitar.org/about/news-stories/press/global-e-waste-monitor-2024-electronic-waste-rising-five-times-faster-documented-e-waste-recycling ; https://www.itu.int/en/ITU-D/Environment/Pages/Publications/The-Global-E-waste-Monitor-2024.aspx")
e(2024,2024,GL,"China",24.48,118.09,"《自然計算科學》估算生成式 AI 電子廢棄物 (Nature Computational Science: E-waste challenges of generative AI)","publication","waste;e-waste;generative ai;hardware",
  "Peng Wang；Ling-Yu Zhang；Asaf Tzachor；Wei-Qiang Chen",
  "2024 年 10 月 28 日論文估計生成式 AI（僅大型語言模型）到 2030 年累計可能產生 120 萬至 500 萬噸電子廢棄物；延長使用與零件再利用可減少約 42%，綜合措施最多減 86%。為粗估上限。","S1-T057",
  "https://api.crossref.org/works/10.1038/s43588-024-00712-6 ; https://www.scientificamerican.com/article/generative-ai-could-generate-millions-more-tons-of-e-waste-by-2030/")
e(2023,2025,SEA,"Malaysia; Indonesia; Thailand; Philippines; United Arab Emirates; United States",3.14,101.69,"巴塞爾行動網絡揭露美國電子廢棄物輸往東南亞 (BAN 'Brokers of Shame' report)","publication","waste;e-waste trade;southeast asia;basel",
  "巴塞爾行動網絡（BAN）；美國出口商",
  "BAN 2025 年 10 月報告：每月約 2,000 個貨櫃（約 3.3 萬噸）舊電子產品離開美國港口；2023 年 1 月至 2025 年 2 月 10 家公司出口逾 1 萬櫃、價值逾 10 億美元，主要流向馬來西亞，其次印尼、泰國、菲律賓、阿聯。負擔由北美轉到東南亞。","S1-T057",
  "https://www.pbs.org/newshour/world/discarded-electronics-from-u-s-causing-e-waste-tsunami-in-southeast-asia-watchdog-says")
e(2024,2025,SEA,"Malaysia; China",3.14,101.69,"馬來西亞全國取締非法電子廢棄物工廠 (Malaysia's Op Hazard crackdown on illegal e-waste plants)","policy","waste;e-waste;enforcement;malaysia",
  "馬來西亞皇家警察；環境局（DOE）",
  "2025 年 2 月 20 日警方公布：2024 年 1 月至 2025 年 2 月共查扣約 38 億令吉電子廢棄物、逮捕 538 人；Op Hazard 突襲 47 處，查扣 2,290 萬公斤。工廠登記在本地人名下、據稱由中國籍人士經營。","S1-T057",
  "https://www.malaymail.com/news/malaysia/2025/02/20/cops-and-doe-seize-rm38b-e-waste-in-nationwide-crackdown-arrest-538-including-kids-as-young-as-two/167358")
e(2025,2025,SEA,"Thailand",13.76,100.50,"泰國擴大電子廢棄物進口禁令 (Thailand expands e-waste import ban)","policy","waste;e-waste;import ban;thailand",
  "泰國商業部",
  "2025 年 6 月 24 日生效的商業部公告，將禁止進口的電子廢棄物品項由 428 項增至 463 項，並改用 HS 2022 稅則代碼防止假申報。東南亞成為已開發國家電子廢棄物的去處，被迫加強管制。","S1-T057",
  "https://www.nationthailand.com/sustaination/40051739")
e(2017,2021,EA,"Japan",35.68,139.69,"東京奧運以回收電子產品製作獎牌 (Tokyo 2020 Medal Project)","program","waste;urban mining;precious metals;recycling",
  "東京奧組委；日本各地方政府；NTT Docomo",
  "2017–2019 年自 78,985 噸舊電子產品（含 600 多萬支手機）提煉金銀銅，製成約 5,000 面獎牌。日本「城市礦山」概念的代表性示範。","",
  "https://www.tokyoupdates.metro.tokyo.lg.jp/en/post-277/")
e(2015,2015,EU,"Belgium",51.17,4.35,"Umicore 霍博肯貴金屬回收廠擴產 (Umicore Hoboken recycling expansion)","other","waste;urban mining;precious metals;e-scrap",
  "Umicore",
  "2015 年 9 月 Umicore 宣布投資 1 億歐元，將比利時霍博肯冶煉回收廠處理量由 35 萬噸擴至 50 萬噸／年，可自 200 多種複雜原料（含電子廢料）回收 17 種金屬。高階貴金屬回收集中在少數歐洲與日本冶煉廠。","",
  "https://www.umicore.com/en/media/newsroom/hoboken-expansion/")
e(2026,2026,EU,"United Kingdom",52.47,-1.84,"英國伯明罕稀土磁鐵回收廠啟用 (HyProMag rare earth magnet recycling facility, Birmingham)","technology","waste;rare earths;magnet recycling;hard drives",
  "伯明罕大學；HyProMag；Mkango",
  "2026 年 1 月 15 日啟用，以氫處理法（HPMS）從硬碟、馬達、風機等廢品中回收稀土磁鐵，每批可回收逾 400 公斤合金，單班年產約 100 噸燒結磁鐵。為英國 25 年來首次商業生產稀土磁鐵。","S1-T111;S3-T207",
  "https://www.birmingham.ac.uk/news/2026/world-leading-rare-earth-magnet-recycling-facility-launches-in-west-midlands")
e(2026,2026,NA,"United States; Canada",33.42,-111.83,"Cyclic Materials 亞利桑那稀土回收廠 (Cyclic Materials opens Mesa, Arizona facility)","technology","waste;rare earths;magnet recycling",
  "Cyclic Materials",
  "加拿大多倫多新創 Cyclic Materials 2026 年 9 月於亞利桑那 Mesa 啟用回收廠，年處理含磁鐵廢品最高 2.5 萬噸，回收的磁鐵料再送化工廠分離為稀土氧化物。北美嘗試以回收降低對中國稀土加工的依賴。","",
  "https://www.wastedive.com/news/rare-earth-recycler-cyclic-materials-opens-first-us-facility-mesa-arizona/830058/")
e(2025,2025,NA,"United States",39.53,-119.75,"Redwood 以退役電動車電池供電 AI 資料中心 (Redwood Energy powers AI data center with second-life EV batteries)","technology","waste;battery recycling;second life;data centers",
  "Redwood Materials；Crusoe",
  "2025 年 6 月 26 日電池回收商 Redwood 在內華達 Sparks 啟用 63 MWh／12 MW 的二次使用電池微電網，用 805 組退役電動車電池為 Crusoe 的 2,000 顆 GPU 模組化資料中心供電。回收業者轉進 AI 電力供應。","",
  "https://techcrunch.com/2025/06/26/redwood-materials-launches-energy-storage-business-and-its-first-target-is-ai-data-centers")

# ---------- M governance ----------
e(2023,2023,EU,"",50.85,4.35,"歐盟晶片法案生效 (European Chips Act enters into force)","policy","governance;subsidies;semiconductors;europe",
  "歐盟執委會；歐洲半導體委員會",
  "2023 年 9 月 21 日生效，目標動員逾 430 億歐元公私投資（歐盟預算約 33 億），分三支柱：Chips for Europe、供應安全、危機監測。執委會稱已批准 19 件首創製造設施國家補助、合計 330 億歐元。","S3-T155",
  "https://digital-strategy.ec.europa.eu/en/factpages/chips-act")
e(2024,2024,EA,"China",39.90,116.41,"中國國家積體電路產業投資基金三期成立 (China's Big Fund III)","policy","governance;subsidies;semiconductors;china",
  "財政部；國有銀行；國家積體電路產業投資基金",
  "2024 年 5 月登記成立，註冊資本 3,440 億人民幣（約 475 億美元），規模大於一期（2014）與二期（2019）。在美國出口管制下以國家資本支持半導體自主。","S3-T144;S3-T159",
  "https://thestar.com.my/business/business-news/2024/05/27/china-sets-up-third-fund-with-us475bil-to-boost-semiconductor-sector")
e(2024,2024,SA,"India; Taiwan",22.25,72.20,"印度核准首座晶圓廠：塔塔與力積電 (India approves Tata–PSMC fab at Dholera)","policy","governance;subsidies;semiconductors;india",
  "印度聯邦內閣；Tata Electronics；力積電（PSMC）",
  "2024 年 2 月 29 日內閣核准古吉拉特 Dholera 晶圓廠（投資 91,000 crore 盧比、月產能 5 萬片晶圓），Semicon India 計畫總預算 76,000 crore 盧比，政府負擔約五成。台灣廠商技術支援印度建立第一座晶圓廠。","S3-T120",
  "https://inc42.com/?p=445693")
e(2024,2030,EA,"Japan",42.82,141.65,"日本 10 兆日圓 AI 與半導體支援方案 (Japan's ¥10 trillion AI and chip support plan)","policy","governance;subsidies;semiconductors;japan;rapidus",
  "日本首相石破茂；經濟產業省；Rapidus",
  "2024 年 11 月 11 日石破茂宣布至 2030 會計年度投入 10 兆日圓（約 650 億美元）支援半導體與 AI，重點包括北海道 Rapidus 2027 年量產先進製程。日本試圖重建 1980 年代失去的晶片地位。","S3-T169",
  "https://www.silicon.co.uk/e-regulation/japan-chip-subsidies-588219")
e(2023,2025,EA,"South Korea",37.57,126.98,"韓國 K-Chips 法提高半導體投資抵稅 (South Korea's K-Chips Act)","policy","governance;subsidies;tax credit;semiconductors;korea",
  "韓國國會；企劃財政部；三星電子；SK 海力士",
  "2023 年 3 月通過 K-Chips 法；2025 年 2 月 27 日修正再提高 5 個百分點：大企業與中堅企業設備投資抵稅率 15%→20%、中小企業 25%→30%，半導體研發抵稅延長至 2031 年。韓國以租稅優惠支撐半導體投資。","S3-T113",
  "https://view.asiae.co.kr/en/article/2025022715351457043")
e(2025,2025,GL,"United States",38.90,-77.04,"美國 AI 擴散規則公布後撤銷 (US AI Diffusion Rule issued and rescinded)","policy","governance;export controls;ai chips;compute",
  "美國商務部產業安全局（BIS）",
  "拜登政府 2025 年 1 月 15 日公布 AI 擴散規則，以三級國家分級限制 AI 晶片出口；川普政府 5 月 13 日在生效前宣布撤銷，同時發布指引警告全球使用華為昇騰晶片可能違反美國出口管制。各國取得算力的規則改為雙邊談判。","S3-T159",
  "https://www.bis.gov/press-release/department-commerce-announces-rescission-biden-era-artificial-intelligence-diffusion-rule-strengthens")
e(2025,2025,NA,"United States",38.90,-77.04,"美國 AI 行動計畫 (America's AI Action Plan)","policy","governance;industrial policy;data centers;export",
  "白宮",
  "2025 年 7 月發布，三支柱為加速 AI 創新、建設美國 AI 基礎設施（資料中心、電網、半導體製造許可簡化）、主導國際 AI 外交與安全（向盟友出口美國 AI、對抗中國在國際標準組織的影響）。","",
  "https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf")
e(2025,2025,GL,"United States",38.90,-77.04,"美國對半導體展開 232 條款國安調查 (Section 232 investigation of semiconductor imports)","policy","governance;tariffs;semiconductors;trade",
  "美國商務部產業安全局（BIS）",
  "聯邦公報 2025 年 4 月 16 日公告商務部依 1962 年貿易擴張法 232 條款，調查半導體、半導體製造設備及其衍生產品進口對國安的影響，徵求意見至 5 月 7 日。為對晶片課關稅鋪路，影響台韓日等出口國。","S3-T155",
  "https://www.federalregister.gov/api/v1/documents/2025-06591.json")
e(2022,2026,GL,"United States",38.90,-77.04,"礦產安全夥伴關係 (Minerals Security Partnership)","institution","governance;critical minerals;alliance",
  "美國國務院；澳洲；加拿大；日本；韓國；英國；德國；法國；歐盟等",
  "2022 年 6 月由美國發起，成員包括澳洲、加拿大、愛沙尼亞、芬蘭、法國、德國、日本、韓國、瑞典、英國、美國與歐盟（後加入印度等），協調關鍵礦產投資。（國務院原頁被擋，日期依 IEA 與維基線索；2026 年 2 月據報由 FORGE 接替，待查證）","S1-T034;S1-T054",
  "https://www.iea.org/policies/16066-minerals-security-partnership ; https://en.wikipedia.org/wiki/Minerals_Security_Partnership")
e(2025,2025,EU,"Ukraine; United States",50.45,30.52,"美烏礦產協議與重建投資基金 (US–Ukraine minerals deal and Reconstruction Investment Fund)","treaty","governance;critical minerals;ukraine;war",
  "美國財政部；美國國際開發金融公司（DFC）；烏克蘭政府",
  "2025 年 4 月 30 日簽署，成立美烏重建投資基金共同投資烏克蘭資源與重建，美方明言資助俄羅斯戰爭者不得受益。戰時以礦產權益換取安全與資金支持。","",
  "https://home.treasury.gov/news/press-releases/sb0126")
e(2024,2030,EU,"",50.85,4.35,"歐盟關鍵原物料法 (EU Critical Raw Materials Act)","policy","governance;critical minerals;recycling;europe",
  "歐盟執委會；歐洲議會；歐盟理事會",
  "2024 年通過，設定 2030 年戰略原物料年消費中至少 10% 本地開採、40% 本地加工、25% 來自回收，且單一第三國供應不得超過 65%。把回收（城市採礦）列為供應安全工具。","",
  "https://single-market-economy.ec.europa.eu/sectors/raw-materials/areas-specific-interest/critical-raw-materials/critical-raw-materials-act_en")
e(2025,2025,GL,"Canada; United States; Japan; Germany; France; Italy; United Kingdom",51.08,-115.06,"G7 關鍵礦產行動計畫 (G7 Critical Minerals Action Plan)","conference","governance;critical minerals;g7;standards",
  "G7 領袖；澳洲；印度；韓國（背書）",
  "2025 年 6 月 17 日 G7 卡納納斯基斯峰會通過，針對「非市場政策」建立以標準與可追溯性為基礎的市場，鼓勵出口信貸與開發銀行投資，並承諾協助資源國能力建設與手工採礦。延續 2023 年日本主導的五點計畫。","",
  "https://www.pm.gc.ca/en/news/statements/2025/06/17/g7-critical-minerals-action-plan")
e(2023,2026,GL,"Japan",34.39,132.46,"G7 廣島 AI 進程 (G7 Hiroshima AI Process)","conference","governance;ai law;g7;code of conduct",
  "G7；日本總務省；Friends Group 成員",
  "2023 年 5 月 G7 廣島峰會啟動，12 月通過綜合政策框架（含先進 AI 指導原則與開發者行為準則），為首個國際性生成式 AI 行為準則，後續有報告框架與 Friends Group。","S3-T162",
  "https://www.soumu.go.jp/hiroshimaaiprocess/en/index.html")
e(2024,2024,GL,"United States",40.75,-73.97,"聯合國大會首份 AI 決議 (First UN General Assembly resolution on AI)","policy","governance;ai law;united nations;digital divide",
  "聯合國大會；美國（提案）",
  "2024 年 3 月 21 日以無異議方式通過、120 多國聯署，促進「安全、可信」且支持永續發展的 AI，並呼籲協助開發中國家公平取得 AI 與提升數位素養。","S3-T156;S3-T164",
  "https://news.un.org/en/story/2024/03/1147831")
e(2024,2026,EA,"South Korea",37.57,126.98,"韓國 AI 基本法 (South Korea's AI Framework Act)","policy","governance;ai law;korea;high-impact ai",
  "韓國國會；科學技術資訊通信部",
  "2024 年 12 月 26 日國會通過、2025 年 1 月 21 日公布、2026 年 1 月 22 日施行：規範高影響 AI 的風險管理、生成式 AI 標示、超大型系統風險評估，境外業者須指定韓國代表，罰鍰最高 3,000 萬韓元。","S3-T162",
  "https://fpf.org/blog/south-koreas-new-ai-framework-act-a-balancing-act-between-innovation-and-regulation/")
e(2025,2025,NA,"United States",38.58,-121.49,"加州 SB 53 前沿 AI 透明法 (California SB 53, Transparency in Frontier AI Act)","policy","governance;ai law;state law;frontier ai",
  "加州州長 Gavin Newsom；加州議會",
  "2025 年 9 月 29 日簽署，要求大型前沿 AI 開發者公開安全框架、向緊急服務辦公室通報重大安全事件、保護吹哨者，並設立公共算力 CalCompute。美國聯邦未立法下，州法成為主要規範。","",
  "https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/")
e(2025,2025,EA,"China",39.90,116.41,"中國《人工智慧生成合成內容標識辦法》 (China's Measures for Labeling AI-Generated Content)","policy","governance;ai law;labeling;china",
  "國家網信辦；工信部；公安部；廣電總局",
  "四部門 2025 年 3 月 14 日公布、9 月 1 日施行，要求 AI 生成合成內容加上顯性與隱性標識。與 2023 年暫行辦法、備案制度構成中國的分段式 AI 管制。","",
  "https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm")
e(2022,2025,GL,"",46.20,6.14,"巴塞爾公約電子廢棄物修正案生效 (Basel Convention e-waste amendments)","treaty","governance;e-waste;basel;trade",
  "巴塞爾公約締約方大會（COP-15）",
  "2022 年 6 月 COP-15 通過、2025 年 1 月 1 日生效：新增 Y49 與 A1181 條目，把非有害電子廢棄物也納入事先知情同意（PIC），所有電子廢棄物跨境運送都須進口國同意。","S1-T245;S1-T057",
  "https://www.basel.int/Implementation/Ewaste/EwasteAmendments/Overview/tabid/9266/Default.aspx")
e(2003,2025,EU,"",50.85,4.35,"歐盟廢電子電機設備指令 (EU WEEE Directive)","policy","governance;e-waste;extended producer responsibility;europe",
  "歐盟執委會",
  "首部 WEEE 指令 2003 年 2 月生效，2012 年 8 月 13 日改版（2014 年 2 月適用），設定回收、再利用目標並建立生產者延伸責任；2025 年 7 月執委會發布評估，決定是否修法。","",
  "https://environment.ec.europa.eu/topics/waste-and-recycling/waste-electrical-and-electronic-equipment-weee_en ; https://www.itu.int/en/ITU-D/Environment/Pages/Publications/The-Global-E-waste-Monitor-2024.aspx")

with open(out,"w",encoding="utf-8",newline="") as f:
    w=csv.writer(f); w.writerow(H)
    for i,r in enumerate(R,1):
        w.writerow([f"G4-{i:03d}"]+r)
print(len(R))
