import json, sys
out = sys.argv[1]
R = []
def add(id, verdict, outcome=None, fields=None, remove=None, addsrc=None, checked=None, note=""):
    d = {"id": id, "verdict": verdict}
    if outcome: d["outcome"] = outcome
    d["fields"] = fields or {}
    d["remove_sources"] = remove or []
    d["add_sources"] = addsrc or []
    d["checked_urls"] = checked or []
    d["note"] = note
    R.append(d)

add("S6-T066", "修正",
    "2024 年 11 月 DEQ 公開資料中心空污許可清單，Virginia Mercury 報導共 177 張、勞登郡占 85 張（原頁被擋，待查證）。Inside Climate News 2025 年 12 月報導全州約 9,000 台備用柴油發電機、勞登郡約 4,700 台，約占一半（Technical.ly 另稱逾 13,500 台，未能開啟核對）。2023 年 DEQ 曾試圖放寬電網吃緊時的使用限制（後續縮限與撤回，待查證）；DEQ 新指引規定 2026 年 7 月 1 日起提出的資料中心空污許可申請須達相當於 Tier 4 的排放標準。",
    remove=[], addsrc=["https://insideclimatenews.org/news/15122025/virginia-regulators-weigh-expanded-use-of-data-centers-polluting-generators/"],
    checked=["https://www.williamsmullen.com/insights/news/legal-news/virginia-tightens-air-permitting-data-center-backup-generators-tier-4","https://insideclimatenews.org/news/15122025/virginia-regulators-weigh-expanded-use-of-data-centers-polluting-generators/"],
    note="Virginia Mercury 與 Technical.ly 皆 403、Wayback 無法使用；Tier 4 適用日為 2026-07-01 起提出的申請（Williams Mullen）；ICN 給出約 9,000 台／勞登約 4,700 台，與原 13,500 台不一致；2023 年放寬案只確認曾提出，縮限過程未能以可開啟來源確認。")

add("S6-T075", "修正",
    "Kontinentalist 2026 年 5 月報導：2026 年 2 月約 50 名居民在柔佛 Gelang Patah 的 Zdata Technologies 資料中心工地外抗議，代表約 1,000 名受施工揚塵影響的居民，工地距最近住家不到 1 公里；抗議者也擔心資料中心用水會加重柔佛頻繁的供水中斷。新加坡外溢的資料中心，把在地負擔留在柔佛社區。",
    checked=["https://kontinentalist.com/stories/data-centres-in-johor-singapore-batam"],
    note="Kontinentalist（2026-05-11 發布）內容相符並補上人數、業者；以非 Wikipedia 單一來源確認，去掉待查證。")

add("S6-T080", "修正",
    "Meta 計畫在 Talavera de la Reina 的 Torrehierro 工業區建 191 公頃的資料中心，2022 年宣布投資約 10 億歐元（環評文件列 7.5 億歐元），經市網取用塔霍河流域（Alberche 系統）的水。用水估計多次下修：2023 年初期文件最高每年 48 億公升、環評後約 6.654 億公升、2026 年地方政府稱約 2 億公升；Meta 只公布預估值。在地團體 Tu Nube Seca Mi Río 與 Ecologistas en Acción、SEO/BirdLife 等以乾旱與流域缺水為由提出批評或異議。",
    checked=["https://www.iagua.es/noticias/redaccion-iagua/meta-ultima-en-talavera-un-centro-de-datos-de-1-000-me-que-se-abastecera-de-agua-del-tajo-por-la-red-municipal","https://www.xataka.com/magnet/meta-esta-a-punto-levantar-talavera-gigante-tecnologico-1-000-millones-usando-agua-tajo","https://www.elsaltodiario.com/inteligencia-artificial/meta-centro-datos-agua-sequia"],
    note="6.654 億公升是環評後的數字，不是下限（初期達 48 億、最新約 2 億）；「保育鳥類」來源未支持（SEO/BirdLife 只就用水提出異議），已刪。")

add("S6-T081", "修正",
    "2025 年 8 月 20 日州公共服務委員會以 4 比 1 通過 Entergy 興建三座燃氣電廠（約 2.2GW；兩座在 Richland Parish、一座在 St. Charles Parish），供應 Meta 在 Richland Parish 的資料中心；Meta 顧問稱 Meta 負擔三座機組 100% 成本。500kV 輸電線、園區滿載 5GW、15 年合約期滿後電費由居民承擔的疑慮（待查證）。",
    checked=["https://www.entergy.com/news/entergy-louisiana-receives-lpsc-approval-for-major-infrastructure-investments-to-support-metas-data-center-and-improve-reliability","https://www.wafb.com/2025/08/20/entergy-gains-regulatory-approval-massive-meta-power-project/?outputType=amp","https://www.ucs.org/about/news/louisiana-ratepayers-lack-protections-against-new-data-center"],
    addsrc=["https://www.wafb.com/2025/08/20/entergy-gains-regulatory-approval-massive-meta-power-project/?outputType=amp","https://www.ucs.org/about/news/louisiana-ratepayers-lack-protections-against-new-data-center"],
    note="4:1、約 2,200MW、Meta 負擔成本由 WAFB 確認；Louisiana Illuminator 與 S&P 被擋，500kV、5GW、15 年／最低帳單細節未能以可開啟來源確認。")

add("S6-T082", "確認",
    checked=["https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report","https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers","https://www.iea.org/reports/energy-and-ai/executive-summary"],
    addsrc=["https://www.iea.org/reports/energy-and-ai/executive-summary"],
    note="DOE 頁確認 58/176TWh、4.4%、325–580TWh、6.7–12%；IEA 執行摘要確認 415TWh 與美國占 45%（187TWh 為相乘推算）。")

add("S6-T089", "修正",
    "Bloomberg 2024 年 11 月估四大科技公司（Amazon、Microsoft、Alphabet、Meta）當年資本支出「遠超過」2,000 億美元，實際 2024 年合計約 2,460 億美元，2025 年預估逾 3,200 億美元（Irish Times 2025）；Bloomberg 2026 年 2 月估 2026 年約 6,500 億美元，較前一年增約六成（各家財年與口徑不同）。資本集中在少數美國企業，帶動晶片、電力、營建整條鏈。",
    remove=["https://www.emarketer.com/content/genai-arms-race--big-tech-pour--400-billion-ai-buildout"],
    addsrc=["https://inquirer.com/business/technology/ai-technology-amazon-google-microsoft-meta-20241104.html","https://www.irishtimes.com/business/2025/02/07/big-tech-lines-up-over-300bn-in-ai-spending-for-2025","https://www.datacenterknowledge.com/hyperscalers/big-tech-to-spend-650b-this-year-as-ai-race-intensifies"],
    checked=["https://inquirer.com/business/technology/ai-technology-amazon-google-microsoft-meta-20241104.html","https://www.irishtimes.com/business/2025/02/07/big-tech-lines-up-over-300bn-in-ai-spending-for-2025","https://www.datacenterknowledge.com/hyperscalers/big-tech-to-spend-650b-this-year-as-ai-race-intensifies"],
    note="Bloomberg／eMarketer 原頁被擋，改用 Inquirer 轉載的 Bloomberg 稿與 DCK 轉載稿；eMarketer「逾 4,000 億」無法核對，改用 Irish Times 的 2024 實際值與 2025 預估。")

add("S6-T090", "確認",
    remove=["https://www.bnnbloomberg.ca/abu-dhabi-targets-100-billion-aum-for-ai-investment-firm-1.2045183"],
    addsrc=["https://fastcompanyme.com/news/abu-dhabi-unveils-ai-investment-firm-aims-100-billion-aum/","https://openai.com/index/announcing-the-stargate-project/"],
    checked=["https://www.mediaoffice.abudhabi/en/technology/abu-dhabi-launches-comprehensive-global-investment-strategy-on-artificial-intelligence/","https://www.thenationalnews.com/business/technology/2024/03/11/abu-dhabi-sets-up-technology-investment-company-mgx-amid-ai-push","https://fastcompanyme.com/news/abu-dhabi-unveils-ai-investment-firm-aims-100-billion-aum/","https://openai.com/index/announcing-the-stargate-project/"],
    note="2024-03-11 成立、穆巴達拉與 G42 為創始夥伴、投資領域皆相符；逾 1,000 億美元 AUM 目標由 Fast Company Middle East 確認；BNN 網址現在內容已不是該報導，移除。")

add("S6-T091", "修正",
    "2024 年 5 月 CoreWeave 取得 Blackstone 領頭、Magnetar 共同領投的 75 億美元債務融資，用於擴充 GPU 機隊以履行客戶合約；前一筆債務以自有 GPU 作擔保，此筆是否同樣以 GPU 抵押，CoreWeave 拒絕評論（The Register 2024）。私募信貸成為 GPU 雲的主要資金來源。",
    checked=["https://investors.coreweave.com/news/news-details/2024/CoreWeave-Secures-7-5-Billion-Debt-Financing-Facility-led-by-Blackstone-and-Magnetar/default.aspx","https://tollbit.theregister.com/2024/05/17/coreweave_debt_deal_with_investment"],
    note="CoreWeave 新聞稿確認日期、金額、領投；The Register 確認前一筆以 GPU 擔保、公司拒絕評論，可去掉待查證。")

add("S6-T094", "確認",
    addsrc=["https://www.rte.ie/news/business/2024/0731/1462730-microsoft-quarterly-results"],
    checked=["https://www.nbcnews.com/business/business-news/microsoft-expects-spend-80-billion-ai-enabled-data-centers-12-months-rcna186176","https://fortune.com/2025/01/03/microsoft-president-ai-electricity-of-our-age-80-billion-spend/","https://www.rte.ie/news/business/2024/0731/1462730-microsoft-quarterly-results"],
    note="NBC 確認 2025-01-03 Brad Smith、800 億、過半在美；557 億美元 FY2024 資本支出由 RTÉ 2024 確認（DCD 被擋）。")

add("S6-T097", "修正",
    "2025 年 3 月以每股 40 美元（低於原定區間）上市、募資約 15 億美元，發行股數從 4,900 萬股縮減為 3,750 萬股；據 CNBC 報導 Nvidia 以 2.5 億美元下單撐場。招股書顯示最大客戶微軟占 2024 年 19 億美元營收的 62%；TechCrunch 報導負債約 76 億美元。從加密挖礦轉型的 GPU 雲，風險集中在少數客戶與債務。",
    addsrc=["https://www.cnbc.com/2025/03/27/coreweave-prices-ipo-at-40-a-share-below-expected-range.html","https://www.sec.gov/Archives/edgar/data/1769628/000119312525044231/d899798ds1.htm"],
    checked=["https://techcrunch.com/2025/03/29/coreweave-co-founder-explains-how-a-closet-of-crypto-mining-gpus-led-to-a-1-5b-ipo","https://www.cnbc.com/2025/03/27/coreweave-prices-ipo-at-40-a-share-below-expected-range.html","https://www.sec.gov/Archives/edgar/data/1769628/000119312525044231/d899798ds1.htm"],
    note="62% 由 S-1 確認（微軟為最大客戶，2023 年 35%、2024 年 62%）；Nvidia 2.5 億為 CNBC 報導的下單目標；負債「約 80 億」改為 TechCrunch 的約 76 億；Axios、Nasdaq 被擋或逾時。")

add("S6-T099", "修正",
    "2025 年 3 月 31 日 Cerebras 宣布已解決 CFIUS 對 G42 投資的疑慮（將 G42 持股改為無表決權股，美國財政部未評論）；2025 年 10 月傳出商務部已核發川普上任後首批對阿聯的 Nvidia 晶片許可，阿聯承諾以等額對美投資相對應；2025 年 11 月 19 日商務部聲明准 G42 與 Humain 購買最多相當於 3.5 萬顆 GB300 的晶片，附安全與申報條件。投資審查與晶片許可成為交換籌碼。",
    addsrc=["https://tollbit.theregister.com/2025/03/31/cerebras_ipo_roadblock/","https://www.thenationalnews.com/future/technology/2025/11/20/uae-ai-nvidia-chips-us/"],
    checked=["https://www.datacenterknowledge.com/data-center-chips/us-approves-some-nvidia-uae-sales-in-trump-ai-diplomacy-step","https://tollbit.theregister.com/2025/03/31/cerebras_ipo_roadblock/","https://www.thenationalnews.com/future/technology/2025/11/20/uae-ai-nvidia-chips-us/"],
    note="參院報告與商務部聲明原頁皆 403；CFIUS 一事改以 The Register 報導 Cerebras 自行宣布為準；3.5 萬顆 GB300 由 The National 確認（未明言「各」，改寫為兩家可購買）；10 月許可與等額投資由 DCK 確認。")

add("S6-T102", "修正",
    "2008–2010 年透過 Mechanical Turk 由約 49,000 名、分布 167 國的工作者判定候選圖片是否符合類別（Hardt & Recht《Patterns, Predictions, and Actions》）；篩選逾 1.6 億張候選圖片、資料集達 1,400 萬張以上（待查證）。2012 年 ILSVRC 使深度學習受到矚目，ImageNet 成為評測基準。評測基準與按件計酬的全球群眾勞動從一開始就綁在一起。",
    addsrc=["https://arxiv.org/abs/2102.05242"],
    checked=["https://en.wikipedia.org/wiki/ImageNet","https://arxiv.org/pdf/2102.05242"],
    note="49,000 人、167 國由 Hardt & Recht 教科書（arXiv 2102.05242，第 158 頁）確認；image-net.org 逾時、qz 被擋，1.6 億與 1,400 萬仍只有 Wikipedia 支持。")

add("S6-T103", "修正",
    "2019 年 4 月 17 日通過 Directive (EU) 2019/790：第 3 條為研究機構與文化遺產機構以科學研究為目的的文字與資料探勘例外，第 4 條為一般例外，但權利人可用適當方式明示保留（網上公開內容可用機器可讀方式，opt-out）；2026 年 7 月 13 日執委會發布研究，評估建立歐盟層級 opt-out 登錄的可行性。是 robots.txt 與「退出」機制在法律上的依據。",
    addsrc=["https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L0790"],
    checked=["https://digital-strategy.ec.europa.eu/en/policies/copyright-legislation","https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019L0790"],
    note="EUR-Lex 條文頁確認第 3、4(3) 條內容與日期；執委會頁確認 2026-07-13 opt-out 登錄可行性研究；去掉待查證，刪除誤植的「（歐盟執委會）」。")

add("S6-T104", "修正",
    "自稱「為非洲、由非洲人」的草根 NLP 社群，2019 年在 Deep Learning Indaba 成立；非洲約有 2,000 種語言卻極少被技術支援；至 2020 年 2 月已發布 38 種以上非洲語言的翻譯成果，並進行 MasakhaNER 等資料集計畫（Masakhane 官網；Orife et al. 2020）。以社群協作自建語料，對抗語言資料的不平等。",
    addsrc=["https://arxiv.org/abs/2003.11529"],
    checked=["https://www.masakhane.io/","https://ar5iv.labs.arxiv.org/html/2003.11529"],
    note="官網確認自我描述、約 2,000 種語言、38 種以上（截至 2020 年 2 月）、MasakhaNER；成立年份由 arXiv 2003.11529「Founded at the Deep Learning Indaba 2019」確認。")

add("S6-T110", "確認",
    checked=["https://gizmodo.com/anti-piracy-group-takes-ai-training-dataset-books3-off-1850743763"],
    note="Gizmodo（2023-08-18）確認 196,640 本、37GB、屬 The Pile、LLaMA 論文列為訓練資料、Rights Alliance 以 DMCA 使 The Eye 下架。")

add("S6-T118", "修正",
    "Taylor & Francis 與 Microsoft 的 AI 授權協議首年價值逾 1,000 萬美元、至 2027 年，出版社未主動告知作者，研究者事後才得知，出版社稱作者仍依原合約領版稅（THE 2024）；Wiley 確認 AI 授權預計收入 4,400 萬美元且作者不能退出（The Bookseller 2024）。研究者的成果透過版權轉讓流向出版社與科技公司。",
    checked=["https://timeshighereducation.com/news/academic-backlash-publisher-lets-microsoft-train-ai-papers","https://thebookseller.com/news/wiley-set-to-earn-44m-from-ai-rights-deals-confirms-no-opt-out-for-authors"],
    note="THE 未提到 T&F 作者「無法退出、無額外報酬」，改寫為出版社未告知、依原合約領版稅；Wiley 4,400 萬美元與不能退出相符。")

add("S6-T121", "修正",
    "2024 年 11 月 19 日於德里高等法院提告，主張 OpenAI 未經授權以其新聞訓練並捏造歸屬 ANI 的內容；DNPA、印度音樂產業協會、印度出版人聯合會等支持 ANI，印度新創 Flux Labs 等支持 OpenAI。2026 年 7 月 24 日法院以訓練使用初步屬合理處理（fair dealing）為由駁回暫時禁制令，本案仍審理中（CMS 2026）。是全球南方首宗重大 LLM 著作權訴訟，並涉及管轄權爭議。",
    checked=["https://cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/ani-media-pvt-ltd-v.-openai-opco-llc"],
    note="CMS 追蹤頁載明 2026-07-24 由 Amit Bansal 法官駁回暫時禁制令、主訴仍進行；補上具體日期，去掉待查證（僅單一律所來源）。")

add("S6-T122", "修正",
    "第 30 條之 4 原則上允許「非享受目的」（如 AI 開發與資料分析）未經授權使用作品，但「不當損害著作權人利益」時不適用；條文於 2018 年 5 月修法整併新設、2019 年 1 月 1 日施行，2024 年 5 月文化廳發布「AI 與著作權的思考方式」概要說明解釋界線（文化廳 2024）。被視為對 AI 訓練最寬鬆的法制之一。",
    addsrc=["https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/h30_hokaisei/"],
    checked=["https://www.bunka.go.jp/english/policy/copyright/pdf/94055801_01.pdf","https://www.bunka.go.jp/seisaku/chosakuken/hokaisei/h30_hokaisei/"],
    note="文化廳英文概要（2024 年 5 月）確認非享受目的與但書；平成 30 年改正頁確認 2018-05-18 成立、2019-01-01 施行；「吸引業者在日訓練」無來源支持，已刪。")

add("S6-T124", "確認",
    checked=["https://www.proofnews.org/apple-nvidia-anthropic-used-thousands-of-swiped-youtube-videos-to-train-ai/"],
    note="Proof News（2024-07-16）確認 173,536 支影片、逾 48,000 頻道、4.89 億字及使用者名單。")

add("S6-T125", "修正",
    "因 AI 使用演員聲音與表演的保障談不攏，2024 年 7 月起罷工約 11 個月，2025 年 6 月達成暫定協議，7 月會員以約 95% 贊成批准 2025 Interactive Media Agreement、罷工正式結束；新約要求使用數位複製前須告知並取得同意，罷工期間演員可暫停同意（PC Gamer、Pocket Gamer.biz 2025）。聲音與表演成為需要同意與報酬的訓練資料。",
    addsrc=["https://www.pocketgamer.biz/video-games-strike-ends-after-11-months-as-sag-aftra-ratifies-new-contract/"],
    checked=["https://www.pcgamer.com/gaming-industry/the-videogame-voice-actors-strike-officially-ends-as-performers-ratify-agreement-between-sag-aftra-and-publishers","https://www.pocketgamer.biz/video-games-strike-ends-after-11-months-as-sag-aftra-ratifies-new-contract/"],
    note="Pocket Gamer.biz 確認 95% 批准、11 個月、6 月暫定協議、同意與告知條款；罷工起始月由 11 個月回推；CBC 被擋。")

add("S6-T129", "修正",
    "2024 年發布 FineWeb：取自 96 個 Common Crawl 快照、約 15 兆 token 的英文網頁資料集，另有 1.3 兆 token 的教育子集 FineWeb-Edu（arXiv 2406.17557）；2026 年 12 月 17 日 Hub 上列有約 118.8 萬個資料集（Hugging Face 網站）。開放平台讓中小團隊也能取得清理過的訓練資料，但英文仍居主導。",
    checked=["https://arxiv.org/abs/2406.17557","https://huggingface.co/datasets"],
    note="FineWeb 數字相符；Hub 資料集數即時變動（核對時為 1,187,645），改寫為約 118.8 萬。")

add("S6-T133", "確認",
    addsrc=["https://blog.cloudflare.com/introducing-pay-per-crawl/"],
    checked=["https://www.niemanlab.org/2025/07/cloudflare-will-block-ai-scraping-by-default-and-launches-new-pay-per-crawl-marketplace/","https://blog.cloudflare.com/introducing-pay-per-crawl/"],
    note="Nieman Lab 確認 7/1 預設封鎖、20% 流量、逾 100 萬客戶；HTTP 402 由 Cloudflare 部落格確認。")

add("S6-T137", "確認",
    checked=["https://www.thestar.com.my/tech/tech-news/2025/01/13/youtubers-are-selling-their-unused-video-footage-to-ai-companies"],
    note="The Star（Bloomberg 稿）確認每分鐘 1–4 美元、4K／空拍／3D 較貴、一般素材 1–2 美元、Troveo 已付逾 500 萬美元。")

add("S6-T142", "修正",
    "2025 年 12 月提出、2026 年 1 月經媒體披露的修正集體訴訟起訴書（Nazemian v. NVIDIA，加州北區聯邦法院）指 Nvidia 資料團隊接洽 Anna's Archive，對方承諾提供約 500 TB 書籍資料；並稱 Nvidia 經 The Pile 使用 Books3，另「依信念」指其下載 LibGen、Sci-Hub、Z-Library 的書。Nvidia 聲請駁回，稱接洽不代表取得原告作品（細節依起訴書說法）。",
    fields={"year_start": "2025"},
    addsrc=["https://storage.courtlistener.com/recap/gov.uscourts.cand.426191/gov.uscourts.cand.426191.226.0.pdf","https://gigazine.net/gsc_news/en/20260120-nvidia-annas-archive","https://gigazine.net/gsc_news/en/20260205-nvidia-annas-archive"],
    checked=["https://storage.courtlistener.com/recap/gov.uscourts.cand.426191/gov.uscourts.cand.426191.226.0.pdf","https://gigazine.net/gsc_news/en/20260120-nvidia-annas-archive","https://gigazine.net/gsc_news/en/20260205-nvidia-annas-archive"],
    note="法院文件（Doc 226，2025-12-08 提出）確認 500 TB、LibGen／Sci-Hub／Z-Library、Books3；Gigazine 2026-01-20 與 2026-02-05 確認披露時間與 Nvidia 駁回理由；Tom's Hardware 正文無法讀取。year_start 改 2025。")

add("S6-T145", "確認",
    checked=["https://www.technologyreview.com/2022/04/20/1050392/ai-industry-appen-scale-data-labels/"],
    note="MIT TR 確認約 20 萬委國人（兩平台合計）、各占勞動力 75%、Scale 發言人稱平均時薪略高於 0.9 美元（屬公司說法）。")

add("S6-T148", "確認",
    checked=["https://dealroom.co/charts/surge-ai-deep-dive"],
    note="Dealroom 確認 2020 成立、自籌資金、Bloomberg 稱 2024 營收約 12 億、逾 100 萬合約工作者、Reuters 150 億以上／Bloomberg 250 億以上估值報導。")

with open(out, "w", encoding="utf-8") as f:
    for d in R:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
from collections import Counter
print(len(R), Counter(d["verdict"] for d in R))
