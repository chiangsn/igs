import csv, sys
OUT = sys.argv[1]
H = "id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources".split(",")
R = []
def e(ys, ye, region, country, lat, lon, name, typ, issue, actors, outcome, linked, sources):
    R.append([ys, ye, region, country, lat, lon, name, typ, issue, actors, outcome, linked, sources])

MOZ = "https://www.mozillafoundation.org/documents/350/Common_Crawl_Mozilla_Foundation_2024.pdf"
# ---------------- H1 web crawling
e(2007, 2026, "Global", "United States", 37.77, -122.42,
  "Common Crawl 開放網頁檔案庫 (Common Crawl open web archive)", "institution",
  "data;web crawling;common crawl;open data;prehistory",
  "Common Crawl 基金會；OpenAI；AWS",
  "2007 年成立的加州小型非營利組織，自 2008 年起爬取網頁並免費透過 AWS 提供，檔案庫逾 9.5 PB（Mozilla 2024）。GPT-3 逾 80% 的訓練 token 來自過濾後的 Common Crawl；2019–2023 年 47 個文字生成 LLM 中至少 64% 使用其過濾版本（Mozilla 2024）。網頁內容的價值由此流向模型開發者，內容生產者多半不知情。",
  "", MOZ)
e(2023, 2024, "Global", "United States", 42.36, -71.09,
  "「同意危機」：網站收緊 AI 爬取授權 (Consent in Crisis: decline of the AI data commons)", "publication",
  "data;robots.txt;web crawling;consent;data provenance",
  "Data Provenance Initiative；Shayne Longpre 等 49 位作者",
  "審查約 14,000 個網域在 2023–2024 年的 robots.txt 與服務條款：C4 資料集約 5% 以上的 token、以及約 28% 以上最活躍的關鍵來源，已被完全禁止 AI 爬取；服務條款層面的限制涵蓋 C4 的 45%（arXiv 2407.14933）。顯示開放網頁作為訓練資料的「公地」正在快速縮小。",
  "", "https://arxiv.org/abs/2407.14933 ; https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3738949a80306cc48a8ea8ba0560f9d-Abstract.html")
e(2025, 2026, "Global", "United States", 37.78, -122.39,
  "Cloudflare 預設封鎖 AI 爬蟲並推出按次付費爬取 (Cloudflare default AI-crawler blocking and Pay Per Crawl)", "technology",
  "data;web crawling;pay per crawl;publishers;infrastructure",
  "Cloudflare；Condé Nast；美聯社；Gannett；Reddit；Pinterest 等",
  "2025 年 7 月 1 日起新客戶預設封鎖 AI 爬蟲，並以 HTTP 402「Payment Required」推出 Pay Per Crawl 試行。Cloudflare 處理約 20% 的網路流量，已有逾 100 萬客戶使用先前的封鎖選項（Nieman Lab 2025）。網路基礎設施業者成為內容與 AI 公司之間的「收費站」。",
  "", "https://www.niemanlab.org/2025/07/cloudflare-will-block-ai-scraping-by-default-and-launches-new-pay-per-crawl-marketplace/")
# ---------------- H2 content licensing
e(2023, 2023, "North America", "United States", 40.71, -74.01,
  "美聯社授權 OpenAI 使用新聞檔案 (AP–OpenAI archive licensing deal)", "other",
  "data;content licensing;news;openai",
  "美聯社（AP）；OpenAI",
  "2023 年 7 月 13 日宣布，OpenAI 取得 AP 自 1985 年以來部分文字檔案的授權，AP 則取得 OpenAI 技術；金額未公開（PBS 2023）。是新聞業第一批 AI 訓練授權交易之一，開啟「授權換技術」模式。",
  "", "https://www.pbs.org/newshour/economy/chatgpt-creator-openai-signs-deal-with-ap-to-license-news-stories")
e(2023, 2024, "North America", "United States", 40.75, -73.99,
  "Shutterstock 圖庫授權 AI 訓練 (Shutterstock AI training data licensing)", "other",
  "data;content licensing;stock images;openai",
  "Shutterstock；OpenAI；Meta；Alphabet；Amazon；Apple；Nvidia",
  "2023 年與 OpenAI 簽六年授權（圖片、影片、音樂與後設資料）；執行長稱 2023 年 AI 授權營收達 1.04 億美元，預估 2027 年最高每年 2.5 億美元；另設「貢獻者基金」補償作品被用於訓練的創作者（AOL/Business Insider 2024）。圖庫從賣給使用者轉向賣給模型公司。",
  "", "https://www.aol.com/shutterstock-earned-over-100-million-170917396.html")
e(2024, 2024, "North America", "United States", 37.78, -122.40,
  "Reddit 授權 Google 以貼文訓練 AI (Reddit–Google data licensing deal)", "other",
  "data;content licensing;user-generated content;platform",
  "Reddit；Google",
  "2024 年 2 月與上市申請同時公布：Google 透過 Reddit Data API 以貼文訓練模型，報導估值約 6,000 萬美元；使用者刪文時 Google 也須刪除（CBS 2024）。使用者無償產出的討論內容成為平台的可出售資產。",
  "", "https://www.cbsnews.com/news/google-reddit-60-million-deal-ai-training")
e(2024, 2024, "North America", "United States", 40.71, -74.01,
  "Stack Overflow 與 OpenAI 合作引發使用者抗議 (Stack Overflow–OpenAI deal and user protest)", "movement",
  "data;content licensing;user-generated content;protest",
  "Stack Overflow；OpenAI；程式開發者社群",
  "2024 年 5 月宣布 OpenAI 透過 OverflowAPI 使用站上問答；部分使用者把高分回答改成抗議文字，遭版主復原並停權 7 天，站方條款不允許撤回已發布內容（ITPro 2024）。顯示志願者知識社群對「被出售」缺乏議價能力。",
  "", "https://www.itpro.com/software/development/stack-overflow-hailed-its-openai-partnership-as-a-boon-for-developers-but-now-disgruntled-users-say-theyre-being-banned-for-deleting-posts")
e(2024, 2024, "North America", "United States; United Kingdom", 40.76, -73.98,
  "News Corp 與 OpenAI 多年內容授權 (News Corp–OpenAI licensing deal)", "other",
  "data;content licensing;news;openai",
  "News Corp；OpenAI；華爾街日報",
  "2024 年 5 月 22 日宣布，涵蓋華爾街日報、MarketWatch、英國 The Sun 等十多個品牌；華爾街日報估計五年價值逾 2.5 億美元（現金與點數），雙方未公開條件（Engadget 2024）。大型傳媒集團以授權換取收入，小型媒體難以取得同等條件。",
  "", "https://www.engadget.com/openai-will-reportedly-pay-250-million-to-put-news-corps-journalism-in-chatgpt-214615249.html")
e(2024, 2024, "Europe", "United Kingdom; United States", 51.51, -0.13,
  "學術出版社出售論文供 AI 訓練 (Taylor & Francis and Wiley AI licensing deals)", "other",
  "data;content licensing;academic publishing;authors",
  "Taylor & Francis（Informa）；Microsoft；Wiley；學術作者",
  "Taylor & Francis 與 Microsoft 的協議首年價值逾 1,000 萬美元、至 2027 年，作者事前不知情、無法退出、也無額外報酬（THE 2024）；Wiley 確認 AI 授權預計收入 4,400 萬美元且作者不能退出（The Bookseller 2024）。研究者的成果透過版權轉讓流向出版社與科技公司。",
  "", "https://timeshighereducation.com/news/academic-backlash-publisher-lets-microsoft-train-ai-papers ; https://thebookseller.com/news/wiley-set-to-earn-44m-from-ai-rights-deals-confirms-no-opt-out-for-authors")
# ---------------- H3 books
e(2005, 2016, "North America", "United States", 40.71, -74.01,
  "作家協會訴 Google 圖書案 (Authors Guild v. Google)", "lawsuit",
  "data;books;fair use;digitization;prehistory",
  "美國作家協會；Google；美國第二巡迴上訴法院；美國最高法院",
  "2005 年作家協會控告 Google 大規模掃描圖書館藏書；2013 年一審、2015 年第二巡迴上訴法院認定掃描與片段顯示屬合理使用，2016 年 4 月最高法院拒絕受理（Publishers Weekly 2016）。這是大規模書籍數位化的法律前史，日後 AI 公司主張訓練屬合理使用時一再援引。",
  "", "https://www.publishersweekly.com/pw/by-topic/digital/copyright/article/70002-supreme-court-rejects-google-books-appeal.html")
e(2023, 2023, "Europe", "Denmark; United States", 55.68, 12.57,
  "丹麥權利聯盟下架 Books3 盜版書資料集 (Rights Alliance takedown of Books3)", "other",
  "data;books;shadow library;piracy;the pile",
  "Rights Alliance（丹麥）；The Eye；EleutherAI；Meta",
  "Books3 收錄約 19.6 萬本盜版書（37 GB 純文字），是 EleutherAI「The Pile」的一部分，Meta LLaMA 論文曾列為訓練資料；2023 年丹麥反盜版組織 Rights Alliance 以 DMCA 通知使託管網站 The Eye 下架（Gizmodo 2023）。影子圖書館是早期 LLM 書籍資料的主要來源。",
  "", "https://gizmodo.com/anti-piracy-group-takes-ai-training-dataset-books3-off-1850743763")
e(2024, 2026, "North America", "United States; United Kingdom", 37.78, -122.40,
  "Anthropic「巴拿馬計畫」：大量收購二手實體書拆裝掃描 (Anthropic Project Panama destructive book scanning)", "program",
  "data;books;used books;destructive scanning;book trade",
  "Anthropic；Better World Books；World of Books（英國）；掃描外包商",
  "2024 年初起，Anthropic 向多家二手書商（含英國的 World of Books）每次購入數萬本書，由外包商切除書脊、掃描後回收紙張；廠商文件提到半年內處理 50 萬至 200 萬本（Euronews 2026，依華盛頓郵報與解封法院文件）。法院在 Bartz 案認定購入後掃描屬合理使用；跨國二手書貿易成為訓練資料供應鏈的一環。",
  "G3-016", "https://euronews.com/culture/2026/08/05/project-panama-how-anthropic-secretly-destroyed-millions-of-books-to-train-its-ai ; https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf ; https://www.audible.com/podcast/The-quest-to-destructively-scan-all-the-worlds-books/B0GKK2RNLZ")
e(2026, 2026, "North America", "United States", 40.71, -74.01,
  "書籍資料仲介匿名大量收購舊書供 AI 掃描 (Book data brokers sourcing print books for AI labs)", "other",
  "data;books;data brokers;used books;model collapse",
  "ISBNdb；匿名 AI 實驗室；Ingram",
  "404 Media 2026 年 7 月報導，自稱全球最大書目資料庫的 ISBNdb 替 AI 實驗室大量採購實體書供掃描，買家受保密協議保護不具名；業者以「2022 年前出版、不含 AI 生成文字」作為賣點，美國最大書商 Ingram 則提醒出版社可選擇退出（TNW 2026）。舊書因「無 AI 汙染」而增值，形成新的中介產業。",
  "G3-012", "https://thenextweb.com/news/ai-companies-buying-old-books-training-data-slop")
e(2024, 2024, "North America", "United States", 40.76, -73.98,
  "HarperCollins 授權非小說書目供 AI 訓練 (HarperCollins AI training license for nonfiction backlist)", "other",
  "data;books;content licensing;authors;opt-in",
  "HarperCollins；Microsoft（據 Bloomberg）；作者經紀人",
  "2024 年 11 月：每本書授權費 5,000 美元、作者與出版社各分 2,500 美元，作者須主動同意，期限三年，限選定的非小說書目（Publishers Weekly 2024）。是大型出版社第一個公開的書籍 AI 授權案，作者團體質疑價格偏低。",
  "", "https://www.publishersweekly.com/pw/print/20241125/96533-agents-authors-question-harpercollins-ai-deal.html")
e(2026, 2026, "North America", "United States", 37.37, -121.96,
  "Nvidia 被控接洽影子圖書館 Anna's Archive (Nvidia–Anna's Archive allegation)", "lawsuit",
  "data;books;shadow library;anna's archive;piracy",
  "Nvidia；Anna's Archive；作者集體訴訟原告",
  "2026 年 1 月修正後的集體訴訟起訴書指 Nvidia 資料團隊接洽 Anna's Archive 取得約 500 TB 書籍資料，並使用 LibGen、Z-Library、Books3 等；Nvidia 聲請駁回，稱接洽不代表取得原告作品（Tom's Hardware 2026；細節依起訴書說法，待查證）。",
  "", "https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-says-annas-archive-contact-does-not-show-pirated-books-were-used-to-train-its-ai")
# ---------------- H10 litigation (Bartz etc.)
e(2025, 2025, "North America", "United States", 37.78, -122.42,
  "Bartz 訴 Anthropic 案合理使用判決 (Bartz v. Anthropic summary judgment)", "lawsuit",
  "data;copyright;fair use;books;piracy",
  "Anthropic；作家 Andrea Bartz 等；加州北區聯邦地院 Alsup 法官",
  "2025 年 6 月判決：以書訓練 LLM「高度轉化」屬合理使用；購入實體書（多為二手）後拆解掃描成數位檔也屬合理使用；但從盜版網站下載並保存的書不屬合理使用，須進入審判（美國著作權局判決摘要）。確立「合法取得」成為訓練資料的關鍵門檻，推升實體書收購。",
  "G3-012", "https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf")
e(2025, 2026, "North America", "United States", 37.78, -122.42,
  "Anthropic 15 億美元著作權和解 (Bartz v. Anthropic $1.5 billion settlement)", "lawsuit",
  "data;copyright;settlement;books;piracy",
  "Anthropic；作者與出版社集體；Martínez-Olguín 法官",
  "2025 年 9 月初步核准、2026 年 7 月 20 日核准：15 億美元、涵蓋逾 48.2 萬本書，約每本 3,000 美元（AP 經 Free Speech Center 2026）。美國著作權史上最大和解，盜版來源的訓練資料出現明確價格。",
  "G3-016", "https://firstamendment.mtsu.edu/post/judge-approves-1-5b-anthropic-settlement-over-pirated-books-used-to-train-chatbot/")
e(2025, 2025, "North America", "United States", 37.78, -122.42,
  "Kadrey 訴 Meta 案 (Kadrey v. Meta Platforms)", "lawsuit",
  "data;copyright;fair use;shadow library;libgen",
  "Meta；作家 Richard Kadrey 等 13 人；Chhabria 法官",
  "2025 年 6 月 25 日判決 Meta 勝訴：原告未能證明市場損害；法院認定 Meta 從 LibGen、Z-Library、Anna's Archive 等取得至少 666 本原告書籍，多經 BT 下載，散布問題仍未解決（Authors Guild 2025）。判決只及於 13 位原告，未確立訓練一律合法。",
  "G3-011", "https://authorsguild.org/news/meta-ai-ruling-meta-gets-technical-win-but-law-favors-authors/")
e(2023, 2026, "North America", "United States", 40.71, -74.00,
  "紐約時報訴 OpenAI 與 Microsoft (New York Times v. OpenAI and Microsoft)", "lawsuit",
  "data;copyright;news;openai",
  "紐約時報；OpenAI；Microsoft；Sidney Stein 法官",
  "紐約時報 2023 年提告，指兩公司以其報導訓練模型、ChatGPT 有時逐字重現內容；2025 年 3 月 26 日法官駁回部分請求但讓主要著作權主張繼續進行，可能進入陪審審判（CBS 2025）。新聞業「告」與「授權」兩條路線並行。",
  "", "https://www.cbsnews.com/news/lawsuit-against-openai-newspaper-copyright")
e(2023, 2025, "Europe", "United Kingdom; United States", 51.51, -0.11,
  "Getty Images 訴 Stability AI 英國判決 (Getty Images v Stability AI, UK High Court)", "lawsuit",
  "data;copyright;stock images;model weights",
  "Getty Images；Stability AI；英格蘭與威爾斯高等法院 Joanna Smith 法官",
  "2025 年 11 月 4 日判決（[2025] EWHC 2863 (Ch)）：Stable Diffusion 模型本身不儲存、不重製 Getty 作品，不構成「侵權複製物」，Getty 的次要侵權主張敗訴，只在少數浮水印商標問題勝訴（判決書；CMS 2025）。訓練地點在英國境外，使英國法難以處理訓練行為本身。",
  "", "https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf ; https://cms.law/en/int/legal-updates/getty-images-v-stability-ai-getty-unsuccessful-in-secondary-copyright-infringement-claim")
e(2024, 2026, "South Asia", "India; United States", 28.61, 77.21,
  "印度 ANI 訴 OpenAI 案 (ANI Media v. OpenAI, Delhi High Court)", "lawsuit",
  "data;copyright;news;jurisdiction;india",
  "亞洲新聞國際社（ANI）；OpenAI；印度數位新聞出版者協會；印度出版商聯合會；印度音樂產業；Flux Labs 等",
  "2024 年 11 月 19 日於德里高等法院提告，主張 OpenAI 未經授權以其新聞訓練並捏造歸屬 ANI 的內容；多個出版與音樂團體加入支持 ANI，印度新創 Flux Labs 等支持 OpenAI。CMS 追蹤頁記載法院 2026 年 7 月以初步認定屬合理處理為由駁回暫時禁制令，本案仍審理中（CMS 2026；日期待查證）。是全球南方首宗重大 LLM 著作權訴訟，並涉及管轄權爭議。",
  "", "https://cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/ani-media-pvt-ltd-v.-openai-opco-llc")
e(2024, 2024, "East Asia", "Japan", 35.68, 139.69,
  "日本著作權法第 30 條之 4 與「AI 與著作權的思考方式」(Japan Copyright Act Article 30-4 and General Understanding on AI and Copyright)", "policy",
  "data;copyright;text and data mining;japan",
  "日本文化廳；文化審議會著作權分科會",
  "第 30 條之 4 原則上允許「非享受目的」（如 AI 開發與資料分析）未經授權使用作品，但「不當損害著作權人利益」時不適用；2024 年 5 月文化廳發布概要說明解釋界線（文化廳 2024；條文 2018 年修法加入，待查證）。被視為對 AI 訓練最寬鬆的法制之一，吸引業者在日訓練。",
  "", "https://www.bunka.go.jp/english/policy/copyright/pdf/94055801_01.pdf")
e(2019, 2019, "Europe", "Belgium", 50.85, 4.35,
  "歐盟數位單一市場著作權指令的文字與資料探勘例外 (EU DSM Directive text and data mining exceptions)", "policy",
  "data;copyright;text and data mining;opt-out;eu",
  "歐盟；歐洲議會；歐盟理事會",
  "2019 年 4 月 17 日通過 Directive (EU) 2019/790（歐盟執委會），第 3 條為研究機構的資料探勘例外、第 4 條為一般例外但權利人可用機器可讀方式保留（opt-out）；2026 年執委會研究建立歐盟層級 opt-out 登錄的可行性（第 3、4 條內容依條文，官方網頁未能自動讀取，待查證）。是 robots.txt 與「退出」機制在法律上的依據。",
  "S3-T162", "https://digital-strategy.ec.europa.eu/en/policies/copyright-legislation ; https://eur-lex.europa.eu/eli/dir/2019/790/oj")
e(2024, 2025, "East Asia", "China; Japan", 23.13, 113.26,
  "廣州互聯網法院奧特曼案 (Ultraman AIGC copyright case, Guangzhou Internet Court)", "lawsuit",
  "data;copyright;generative ai;platform liability;china",
  "上海新創華文化發展公司（奧特曼授權方）；生成式 AI 服務商；廣州互聯網法院；杭州中級人民法院",
  "2024 年 2 月廣州互聯網法院認定生成服務商產出與奧特曼實質相似的圖像侵權，判賠 1 萬元人民幣並要求防範措施；同一權利人另案（LoRA 訓練平台）在杭州二審維持判賠 3 萬元，法院對訓練階段採寬鬆、對生成階段採嚴格標準（歐盟 IP Helpdesk 2025）。中國以「服務商注意義務」而非訓練合法性處理問題。",
  "", "https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/ultraman-ai-case-china-defining-copyright-liability-generative-ai-providers-2025-02-18_en")
# ---------------- H4 video / voice
e(2024, 2024, "Global", "United States", 37.42, -122.08,
  "YouTube 字幕被用於訓練 AI (YouTube subtitles in The Pile)", "publication",
  "data;video;youtube;creators;the pile",
  "Proof News；WIRED；EleutherAI；Apple；Nvidia；Anthropic；Salesforce",
  "2024 年 7 月調查：EleutherAI「YouTube Subtitles」資料集含 173,536 支影片、逾 48,000 個頻道的字幕（約 4.89 億字），被 Apple、Nvidia、Anthropic、Salesforce 等透過 The Pile 使用（Proof News 2024）。影音創作者的勞動在不知情下進入訓練資料。",
  "", "https://www.proofnews.org/apple-nvidia-anthropic-used-thousands-of-swiped-youtube-videos-to-train-ai/")
e(2025, 2025, "Global", "United States", 34.05, -118.24,
  "創作者出售未發布影片素材給 AI 公司 (Creators licensing unused video footage to AI firms)", "other",
  "data;video;content licensing;creators;intermediaries",
  "OpenAI；Google；Moonvalley；Troveo AI；Calliope Networks；YouTube 創作者",
  "2025 年 1 月報導：AI 公司以每分鐘 1–4 美元收購未公開影片，4K、空拍與 3D 動畫較貴，一般平台素材約 1–2 美元；中介商 Troveo 已付給創作者逾 500 萬美元（The Star 轉載 Bloomberg 2025）。影片授權形成按分鐘計價的新市場與仲介層。",
  "", "https://www.thestar.com.my/tech/tech-news/2025/01/13/youtubers-are-selling-their-unused-video-footage-to-ai-companies")
e(2024, 2025, "North America", "United States", 34.07, -118.36,
  "美國電玩配音員罷工爭取 AI 保障 (SAG-AFTRA video game strike over AI)", "movement",
  "data;voice;performers;union;consent",
  "SAG-AFTRA；電玩公司；配音與動作捕捉演員",
  "因 AI 使用演員聲音與表演的保障談不攏，2024 年 7 月起罷工近一年，2025 年 7 月會員批准新協議、罷工正式結束，工會稱取得 AI 相關讓步（PC Gamer 2025；條款細節待查證）。聲音與表演成為需要同意與報酬的訓練資料。",
  "", "https://www.pcgamer.com/gaming-industry/the-videogame-voice-actors-strike-officially-ends-as-performers-ratify-agreement-between-sag-aftra-and-publishers ; https://www.cbc.ca/lite/story/1.7556903")
# ---------------- H5 user data
e(2024, 2025, "Europe", "Ireland; United States", 53.35, -6.26,
  "Meta 以歐盟用戶公開內容訓練 AI 的暫停與恢復 (Meta EU user-data AI training pause and resumption)", "policy",
  "data;user data;gdpr;data protection;meta",
  "Meta；愛爾蘭資料保護委員會（DPC）；noyb；英國 ICO",
  "2024 年 6 月在 DPC 壓力與 noyb 向多國提出 11 件申訴後暫停（TechCrunch 2024）；2025 年 4 月宣布恢復，以臉書與 IG 成年用戶公開貼文訓練，提供反對表單、排除私訊與未成年人（TechCrunch 2025）。使用者內容以「正當利益」為法律基礎被納入訓練，選擇退出而非同意。",
  "S3-T148", "https://techcrunch.com/2024/06/14/meta-pauses-plans-to-train-ai-using-european-users-data-bowing-to-regulatory-pressure ; https://techcrunch.com/2025/04/14/meta-to-start-training-its-ai-models-on-public-content-in-the-eu")
e(2024, 2024, "Europe", "Ireland; United States", 53.34, -6.25,
  "愛爾蘭 DPC 對 X 以歐盟貼文訓練 Grok 提起訴訟 (Irish DPC proceedings against X over Grok training)", "lawsuit",
  "data;user data;gdpr;data protection;x",
  "X（Twitter International）；愛爾蘭資料保護委員會；xAI",
  "X 在 2024 年 5 月 7 日至 8 月 1 日間以歐盟／歐洲經濟區用戶公開貼文訓練 Grok；DPC 8 月向高等法院提起程序，X 同意暫停（Irish Times 2024），9 月 4 日 X 承諾永久化、程序終結（DPC 2024）。顯示資料保護機關是歐洲擋下訓練資料擴張的主要工具。",
  "S3-T148", "https://www.dataprotection.ie/news-media/press-releases/data-protection-commission-welcomes-conclusion-proceedings-relating-xs-ai-tool-grok ; https://www.irishtimes.com/business/2024/08/08/x-stopped-using-eu-user-data-to-train-its-ai-tool-dpc-says/")
e(2024, 2024, "North America", "United States", 37.37, -122.04,
  "LinkedIn 未先改條款即以用戶資料訓練 AI (LinkedIn trains AI on user data before updating terms)", "policy",
  "data;user data;opt-out;platform",
  "LinkedIn；Microsoft；愛爾蘭 DPC",
  "2024 年 9 月被揭露先以美國用戶資料訓練「內容生成 AI」後才更新隱私政策，提供選擇退出開關；歐盟、歐洲經濟區與瑞士用戶被排除（TechCrunch 2024）。同一平台因法制差異，對不同地區用戶採不同做法。",
  "", "https://techcrunch.com/2024/09/18/linkedin-scraped-user-data-for-training-before-updating-its-terms-of-service")
# ---------------- H6 data brokers / marketplaces
e(2026, 2026, "Europe", "United Kingdom; United States", 51.51, -0.13,
  "Cloudflare 收購 AI 資料授權市集 Human Native (Cloudflare acquires Human Native)", "other",
  "data;data marketplace;content licensing;intermediaries",
  "Cloudflare；Human Native",
  "2026 年 1 月 15 日宣布收購 2024 年成立、由英國創投支持的 AI 資料市集 Human Native，讓創作者整理、定價、授權內容給 AI 開發者，並與 Pay Per Crawl 整合（Cloudflare 新聞稿 2026）。資料授權中介由新創被基礎設施巨頭整併。",
  "G3-003", "https://www.cloudflare.com/press/press-releases/2026/cloudflare-strengthens-content-offering-to-ai-companies-with-acquisition-of-human-native/ ; https://blog.cloudflare.com/human-native-joins-cloudflare/")
e(2024, 2026, "Global", "United States; France", 40.71, -74.01,
  "Hugging Face 開放資料集平台與 FineWeb (Hugging Face Hub datasets and FineWeb)", "technology",
  "data;open datasets;hugging face;common crawl",
  "Hugging Face；開源社群",
  "2024 年發布 FineWeb：取自 96 個 Common Crawl 快照、約 15 兆 token 的英文網頁資料集，另有 1.3 兆 token 的教育子集（arXiv 2406.17557）；至 2026 年 12 月 17 日 Hub 上列有 1,187,603 個資料集（Hugging Face 網站）。開放平台讓中小團隊也能取得清理過的訓練資料，但英文仍居主導。",
  "G3-001", "https://arxiv.org/abs/2406.17557 ; https://huggingface.co/datasets")
# ---------------- H7 local language / sovereign corpora
e(2019, 2026, "Sub-Saharan Africa", "South Africa; Nigeria; Kenya", -26.20, 28.05,
  "Masakhane 非洲語言自然語言處理社群 (Masakhane grassroots African NLP community)", "movement",
  "data;local languages;africa;open science",
  "Masakhane 社群（30 個非洲國家、逾千名參與者）",
  "自稱「由非洲人為非洲打造」的草根社群，非洲有 2,000 多種語言卻極少被技術支援；已發布 38 種以上非洲語言的翻譯成果與 MasakhaNER 等資料集（Masakhane 官網；成立年份待查證）。以社群協作自建語料，對抗語言資料的不平等。",
  "", "https://www.masakhane.io/")
e(2024, 2024, "Sub-Saharan Africa", "South Africa", -26.20, 28.05,
  "Lelapa AI 發布非洲語言小模型 InkubaLM (Lelapa AI InkubaLM)", "technology",
  "data;local languages;africa;small language model",
  "Lelapa AI（南非）；Microsoft AI for Good",
  "2024 年 8 月發布 4 億參數模型，以 19 億 token 涵蓋祖魯語、約魯巴語、斯瓦希里語、科薩語、豪薩語（含英法共 24 億 token），模型與資料集公開於 Hugging Face（模型卡；arXiv 2408.17024）。以小模型因應非洲語料與算力稀缺。",
  "G3-033", "https://huggingface.co/lelapa/InkubaLM-0.4B ; https://arxiv.org/abs/2408.17024")
e(2022, 2026, "South Asia", "India", 13.01, 80.24,
  "印度 Bhashini 國家語言翻譯任務與 AI4Bharat 資料管理單位 (Bhashini and AI4Bharat Data Management Unit)", "program",
  "data;local languages;india;sovereign ai;open datasets",
  "印度電子資訊科技部（MeitY）；AI4Bharat（IIT Madras）",
  "Bhashini 要支援印度憲法承認的全部 22 種語言的翻譯、語音辨識與合成；2022 年 5 月 AI4Bharat 被指定為資料管理單位，負責建立開放資料集與標註工具（AI4Bharat 2022 報告）。國家主導建立在地語言語料，作為數位公共基礎建設。",
  "", "https://indicnlp.ai4bharat.org/static/documents/DMU_Data_Report_May_2022.pdf")
e(2023, 2026, "Southeast Asia", "Singapore", 1.35, 103.82,
  "新加坡 SEA-LION 東南亞語言模型 (AI Singapore SEA-LION)", "program",
  "data;local languages;southeast asia;sovereign ai",
  "AI Singapore；新加坡資訊通信媒體發展局；A*STAR",
  "以 11 種東南亞語言訓練，東南亞語料約佔 13%、英文約 63%、中文逾 9%；人權專家擔心政府支持的模型重現官方史觀，例如對蘇哈托的描述偏重政績（Context 2024）。區域語言模型的語料組成本身就是政治選擇。",
  "", "https://www.context.news/ai/singapore-builds-ai-model-to-represent-southeast-asians")
e(2023, 2025, "Middle East & North Africa", "United Arab Emirates; United States", 24.45, 54.38,
  "阿聯 Jais 阿拉伯語大型語言模型 (Jais Arabic LLM)", "technology",
  "data;local languages;arabic;sovereign ai;translation",
  "Inception（G42 子公司）；穆罕默德·本·扎耶德人工智慧大學（MBZUAI）；Cerebras",
  "2023 年 8 月發布 130 億參數模型，訓練資料 3,950 億 token 中阿拉伯語僅 1,160 億、英文 2,790 億，並以機器翻譯把英文維基與書籍轉為阿拉伯語補足；服務 4 億多阿拉伯語使用者（Cerebras 2023）。高品質阿拉伯語語料稀缺，需靠翻譯與爬取補充。",
  "", "https://www.cerebras.ai/press-release/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception ; https://www.cerebras.ai/blog/jais-a-new-pinnacle-in-open-arabic-nlp")
e(2023, 2025, "East Asia", "Taiwan; United States", 25.03, 121.56,
  "台灣可信任生成式 AI 對話引擎 TAIDE (TAIDE Trustworthy AI Dialogue Engine)", "program",
  "data;local languages;taiwan;sovereign ai;licensed data",
  "國科會；國家高速網路與計算中心；Meta（Llama 基礎模型）",
  "以 Meta Llama 為底、加入繁體中文資料再訓練；團隊指出要做可商用模型，必須取得「可商用授權中文資料」（TechNews 2024）。2025 年 2 月公布基於 Llama 3.1 的可商用 TAIDE 8B，國科會表示預算刪減影響計畫（TechNews 2025）。在地語料授權是主權模型的主要瓶頸。",
  "", "https://technews.tw/2024/04/30/tw-ai-llm-taide/ ; https://technews.tw/2025/02/13/taide-8b-launched/")
e(2021, 2025, "Europe", "Norway", 59.91, 10.75,
  "挪威國家圖書館以館藏建立語言模型 (National Library of Norway AI Lab corpora)", "program",
  "data;national library;local languages;copyright;compensation",
  "挪威國家圖書館 AI 實驗室；挪威權利人組織",
  "2021 年以館藏約 200 年的挪威文數位化文本發布 NB-BERT（模型卡）；後續研究量化出版社持有的書籍與報紙對挪威語 LLM 的貢獻，作為設計作者補償機制的依據（arXiv 2412.09460）。國家圖書館法定送存館藏成為主權語料來源。",
  "", "https://huggingface.co/NbAiLab/nb-bert-base ; https://arxiv.org/abs/2412.09460")
# ---------------- H8 synthetic data / distillation
e(2024, 2024, "Global", "United Kingdom", 51.75, -1.26,
  "「模型崩潰」研究：以 AI 生成資料遞迴訓練會劣化 (Model collapse study, Nature)", "publication",
  "data;synthetic data;model collapse;research",
  "Ilia Shumailov、Yarin Gal 等（牛津、劍橋等）",
  "2024 年 7 月刊於 Nature：模型若反覆以前代模型產出訓練，原始分布的尾端會消失，LLM、VAE 等皆然；作者認為人類產生的真實資料將更有價值（牛津 OATML 頁面）。為「2022 年前舊書」與人類資料溢價提供理論依據。",
  "G3-013", "https://oatml.cs.ox.ac.uk/publications/202407_Shumailov_ModelCollapse.html ; https://ora.ox.ac.uk/objects/uuid:fa1155e9-c2ff-436a-8391-455b622f4e64")
e(2025, 2025, "North America", "United States", 32.72, -117.16,
  "Nvidia 收購合成資料公司 Gretel (Nvidia acquires Gretel)", "other",
  "data;synthetic data;privacy;acquisition",
  "Nvidia；Gretel Labs",
  "2025 年 3 月據 Wired 報導以九位數美元收購，高於 Gretel 最近 3.2 億美元估值；Gretel 2019 年成立、生成保留統計特性但保護隱私的合成資料，募資 6,550 萬美元（SiliconANGLE 2025）。晶片巨頭向上整合資料生成工具。",
  "", "https://siliconangle.com/2025/03/19/nvidia-reportedly-acquires-gretel-320m-strengthen-ai-training-tools/")
e(2025, 2025, "East Asia", "China; United States", 30.27, 120.16,
  "OpenAI 與 Microsoft 調查 DeepSeek 蒸餾指控 (OpenAI–DeepSeek distillation allegations)", "other",
  "data;distillation;geopolitics;terms of service",
  "OpenAI；Microsoft；DeepSeek（杭州）；白宮 AI 顧問 David Sacks",
  "2025 年 1 月 DeepSeek-R1 爆紅後，Microsoft 資安人員懷疑與 DeepSeek 有關者在 2024 年秋透過 OpenAI API 大量擷取資料，OpenAI 條款禁止用輸出開發競爭模型（TechCrunch 2025）；DeepSeek 未承認。模型輸出本身成為被爭奪的訓練資料。",
  "", "https://techcrunch.com/2025/01/29/microsoft-probing-whether-deepseek-improperly-used-openais-api/")
e(2026, 2026, "East Asia", "China; United States", 39.90, 116.40,
  "Anthropic 指控中國實驗室大規模蒸餾 Claude (Anthropic report on distillation attacks)", "publication",
  "data;distillation;geopolitics;export controls",
  "Anthropic；DeepSeek；月之暗面（Moonshot）；MiniMax",
  "2026 年 2 月 23 日 Anthropic 稱約 24,000 個詐冒帳號與 Claude 進行逾 1,600 萬次互動：MiniMax 逾 1,300 萬、Moonshot 逾 340 萬、DeepSeek 逾 15 萬次（Anthropic 2026；為單方說法）。蒸餾被框架為出口管制與國安問題。",
  "G3-042", "https://anthropic.com/news/detecting-and-preventing-distillation-attacks")
# ---------------- H9 benchmarks
e(2008, 2012, "Global", "United States", 40.35, -74.66,
  "ImageNet 以群眾外包標註建立評測基準 (ImageNet crowdsourced benchmark)", "program",
  "data;benchmark;crowdwork;mechanical turk;prehistory",
  "李飛飛（Princeton／Stanford）；Amazon Mechanical Turk 工作者",
  "2008–2010 年透過 Mechanical Turk 由約 49,000 名、分布 167 國的工作者篩選與標註逾 1.6 億張候選圖片，資料集達 1,400 萬張以上，成為深度學習評測基準（Wikipedia；數字待查證）。評測基準與按件計酬的全球群眾勞動從一開始就綁在一起。",
  "", "https://en.wikipedia.org/wiki/ImageNet")
e(2024, 2025, "North America", "United States", 37.77, -122.42,
  "FrontierMath 評測由 OpenAI 出資未揭露爭議 (FrontierMath funding disclosure controversy)", "other",
  "data;benchmark;conflict of interest;evaluation",
  "Epoch AI；OpenAI；數學家貢獻者",
  "Epoch AI 2025 年 1 月說明：OpenAI 委託其製作 300 題高等數學題並擁有題目與解答，另有 50 題保留集；Epoch 承認未及早向貢獻者揭露贊助（Epoch AI 2025）。評測基準的出資與存取權影響其公信力。",
  "", "https://epoch.ai/blog/openai-and-frontiermath ; https://techcrunch.com/2025/01/19/ai-benchmarking-organization-criticized-for-waiting-to-disclose-funding-from-openai")
e(2025, 2025, "North America", "United States", 37.87, -122.27,
  "Llama 4 以實驗版衝 LMArena 排行榜爭議 (Llama 4 Maverick LMArena controversy)", "other",
  "data;benchmark;leaderboard;evaluation",
  "Meta；LMArena",
  "2025 年 4 月 Meta 以未公開的「對話最佳化」實驗版取得 LMArena 高分，未修改的正式版排名低於 GPT-4o 等；LMArena 道歉並修改政策（TechCrunch 2025）。群眾投票式排行榜成為行銷戰場，評測本身形成產業。",
  "", "https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark")

# =============== I layer (labor)
e(2018, 2021, "Latin America & Caribbean", "Venezuela; United States; Australia", 10.49, -66.88,
  "委內瑞拉經濟崩潰下的資料標註勞動 (Venezuelan data labelers during economic crisis)", "other",
  "labor;data labeling;crowdwork;crisis;venezuela",
  "Scale AI（Remotasks）；Appen；Hive Micro；Spare5；委內瑞拉工作者",
  "2018 年中約 20 萬委內瑞拉人註冊 Hive Micro 與 Spare5，佔其勞動力 75%；Remotasks 稱委國工作者平均時薪略高於 0.9 美元（MIT Technology Review 2022）。標註平台在經濟危機地區尋找最便宜的高學歷勞動力。",
  "", "https://www.technologyreview.com/2022/04/20/1050392/ai-industry-appen-scale-data-labels/")
e(2021, 2023, "Sub-Saharan Africa", "Kenya; United States", -1.29, 36.82,
  "OpenAI 透過 Sama 在肯亞外包有害內容標註 (Sama Kenya labeling for OpenAI)", "other",
  "labor;content moderation;data labeling;outsourcing;kenya",
  "OpenAI；Sama；肯亞標註員",
  "2021 年 11 月起約三十多名肯亞員工標註性暴力、仇恨言論等文字，供 ChatGPT 有害內容偵測；OpenAI 付 Sama 每小時 12.5 美元，員工實領約 1.32–2 美元，合約總額約 20 萬美元，Sama 於 2022 年 2 月提前終止（TIME 2023）。AI「安全」的成本由南方勞工的心理健康承擔。",
  "S3-T160", "https://time.com/6247678/openai-chatgpt-kenya-workers/")
e(2022, 2023, "Latin America & Caribbean", "Colombia; France; China", 4.71, -74.07,
  "哥倫比亞 Teleperformance 的 TikTok 內容審核員調查 (Teleperformance Colombia TikTok moderators)", "policy",
  "labor;content moderation;outsourcing;union;colombia",
  "Teleperformance（法國）；TikTok（字節跳動）；哥倫比亞勞動部",
  "2022 年 10 月 TIME 與 TBIJ 揭露審核員日薪低至 10 美元、需看兒虐與自殺影片；哥倫比亞勞動部隨即調查打壓工會、創傷性工作條件與低薪，Teleperformance 在哥國雇用逾 42,000 人（TIME 2022），2023 年簽約保障員工組工會（TBIJ 2023）。",
  "", "https://time.com/6231625/tiktok-teleperformance-colombia-investigation ; https://thebureauinvestigates.com/stories/2023-04-19/teleperformance-signs-historic-agreement-allowing-colombian-workers-to-unionise")
e(2023, 2023, "Sub-Saharan Africa", "Kenya; United States; China", -1.29, 36.82,
  "非洲內容審核員工會在奈洛比成立 (African Content Moderators Union founded in Nairobi)", "movement",
  "labor;union;content moderation;kenya",
  "逾 150 名非洲內容審核與標註工作者；Sama；Majorel；Meta；TikTok；OpenAI",
  "2023 年 5 月 1 日逾 150 名為 Facebook、TikTok、ChatGPT 工作的外包審核員與標註員在奈洛比投票成立工會（TIME 2023）。是 AI 資料勞動者跨公司組織的里程碑。",
  "S3-T160;G3-048", "https://time.com/6275995/chatgpt-facebook-african-workers-union/")
e(2023, 2025, "Global", "United Kingdom", 51.76, -1.25,
  "Fairwork 雲端工作平台評比 (Fairwork Cloudwork Ratings)", "publication",
  "labor;platform work;ratings;data labeling",
  "牛津網路研究所 Fairwork 計畫；Scale／Remotasks；Appen；Amazon Mechanical Turk",
  "2023 年評比 15 個平台，無一達到公平工作最低標準；Scale／Remotasks 僅得 1 分、Appen 3 分、Mechanical Turk 0 分（滿分 10）；客戶多在全球北方、工作者多在全球南方（OII 2023）。",
  "", "https://www.oii.ox.ac.uk/new-oxford-report-sheds-light-on-labour-malpractices-in-the-remote-work-and-ai-booms/ ; https://fairwork.oii.ox.ac.uk/en/ratings/platforms/cloudwork-clickworker/?y=2021")
e(2024, 2026, "Global", "Germany; United States", 52.52, 13.40,
  "資料工作者調查計畫 (Data Workers' Inquiry)", "program",
  "labor;participatory research;data workers;content moderation",
  "DAIR 研究所；Weizenbaum 研究所；柏林工業大學；委內瑞拉、肯亞、敘利亞、巴西等地資料工作者",
  "由資料工作者擔任社群研究者，自訂問題並以 zine、紀錄片、漫畫、Podcast 等形式發表；涵蓋九國五大洲（Data Workers' Inquiry 網站；啟動年份待查證）。工作者從被研究者變成知識生產者。",
  "", "https://data-workers.org/")
e(2024, 2024, "Sub-Saharan Africa", "Kenya; Nigeria; Pakistan; United States", -1.29, 36.82,
  "Remotasks 突然退出肯亞等國 (Remotasks shuts out workers in Kenya, Nigeria and Pakistan)", "other",
  "labor;data labeling;platform exit;kenya",
  "Scale AI（Remotasks）；AirTM；肯亞標註員",
  "2024 年 3 月 8 日起 Remotasks 停止在肯亞運作，用戶被移出專案（Citizen Digital 2024）；據 Rest of World 報導奈及利亞、巴基斯坦同遭切斷（待查證）。前工作者記述支付平台 AirTM 自 2023 年 12 月凍結收入、帳號於 3 月 9 日永久關閉（Data Workers' Inquiry）。平台可隨時撤出，風險全落在工作者。",
  "", "https://citizen.digital/tech/users-unable-to-access-popular-online-gig-site-remotasks-amid-reports-of-kenya-closure-n338360 ; https://data-workers.org/mophat/")
e(2025, 2025, "North America", "United States", 37.77, -122.42,
  "Meta 斥資 143 億美元入股 Scale AI (Meta invests in Scale AI)", "other",
  "labor;data labeling;investment;scale ai",
  "Meta；Scale AI；Alexandr Wang；Google；OpenAI",
  "2025 年 6 月 Meta 以 143 億美元取得 Scale AI 49% 無投票權股份，創辦人 Alexandr Wang 轉任 Meta；Scale 估值逾 290 億美元，Google、OpenAI 等客戶隨即表示另找供應商（Scale 2025；The Batch 2025）。標註產業的價值集中在平台公司，而非分散各國的標註員。",
  "G3-047;G3-053", "https://scale.com/blog/scale-ai-announces-next-phase-of-company-evolution ; https://www.deeplearning.ai/the-batch/meta-invests-14-3-billion-in-scale-ai-hires-ceo-alexandr-wang")
e(2019, 2023, "East Asia", "China", 37.13, 110.13,
  "陝西清澗縣農村婦女資料標註中心 (Rural data labeling centers in Qingjian, Shaanxi)", "program",
  "labor;data labeling;rural;women;poverty alleviation",
  "愛豆（Aidou）計畫；中國婦女發展基金會；螞蟻集團；清澗愛豆公司",
  "2019 年起在陝北黃土高原的清澗設點，雇用逾 900 名在地人、約七成為 90 後母親，月薪約 4,000–5,000 元人民幣，杭州同業約 1 萬元；全中國標註市場約 50.8 億元人民幣、據專家估計近 200 萬名標註員（Sixth Tone 2023）。",
  "G3-056", "https://www.sixthtone.com/news/1014142/across-china%2C-an-unseen-rural-workforce-is-shaping-the-future-of-ai")
e(2025, 2028, "East Asia", "China", 39.90, 116.40,
  "國家發改委推動資料標註產業與標註基地 (NDRC opinions on the data labeling industry)", "policy",
  "labor;data labeling;industrial policy;china",
  "國家發展改革委員會；國家數據局；貴州省",
  "2025 年 1 月 13 日發布意見，目標到 2027 年產業年複合成長率逾 20%，政府建設一批資料標註基地並扶植企業（CSET 譯本）。貴州 2025 年 11 月宣布 2026 年達約 2 萬名、2028 年約 5 萬名標註人員，企業依規模可獲 100 萬至 1,000 萬元獎勵（China Daily 2025）。",
  "S3-T144", "https://cset.georgetown.edu/publication/china-ndrc-data-labeling-opinions/ ; https://regional.chinadaily.com.cn/wic/2025-11/16/c_1142977.htm")
e(2023, 2026, "North America", "United States", 37.77, -122.42,
  "Mercor 以高學歷專家按時計酬訓練模型 (Mercor expert-data marketplace)", "other",
  "labor;rlhf;expert annotation;gig work",
  "Mercor；科學家、醫師、律師等專家承包者；AI 實驗室",
  "2025 年 10 月以 100 億美元估值募得 3.5 億美元；名冊逾 3 萬名專家，平均時薪逾 85 美元，每天付給承包者逾 150 萬美元（TechCrunch 2025）。標註勞動分化：高學歷專家按時計酬，與南方按件計酬並存。",
  "", "https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/")
e(2020, 2025, "North America", "United States", 37.77, -122.42,
  "Surge AI：專家標註供應商的營收破十億 (Surge AI expert data labeling)", "other",
  "labor;rlhf;expert annotation;data labeling",
  "Surge AI；Edwin Chen；Google；Anthropic；OpenAI",
  "2020 年成立、無創投資金，據 Bloomberg 2024 年營收約 12 億美元，合約工作者網絡逾 100 萬人；2025 年估值報導介於 150 億至 250 億美元以上（Dealroom 彙整）。RLHF 與專家資料成為標註產業最賺錢的一段。",
  "G3-057", "https://dealroom.co/charts/surge-ai-deep-dive")
e(2022, 2022, "East Asia", "China; Taiwan; United States", 34.75, 113.63,
  "富士康鄭州 iPhone 廠工人抗議 (Foxconn Zhengzhou worker protests)", "movement",
  "labor;electronics assembly;migrant workers;covid",
  "富士康（鴻海）；Apple；鄭州廠工人",
  "2022 年 11 月 22–23 日，數千名工人因新進員工獎金承諾跳票與封閉式防疫管理抗議，遭警方毆打與拘留；該工業區雇用約 20 萬人（PBS 2022）。消費電子與 AI 伺服器組裝依賴大量內地流動勞工。",
  "", "https://www.pbs.org/newshour/world/workers-beaten-detained-after-zero-covid-protests-at-chinese-iphone-factory")
e(2024, 2026, "Sub-Saharan Africa", "Democratic Republic of the Congo; France; Belgium; United States", -1.68, 29.22,
  "剛果民主共和國在法比兩國對 Apple 提出刑事告訴 (DRC criminal complaints against Apple over conflict minerals)", "lawsuit",
  "labor;conflict minerals;3tg;supply chain;drc",
  "剛果民主共和國政府；Apple 法國與比利時子公司；Global Witness",
  "2024 年 12 月 17 日向巴黎檢察官與比利時調查法官提告，指 Apple 供應鏈含東剛果衝突區的錫、鉭、鎢、金並以「乾淨供應鏈」誤導消費者；Apple 否認並稱已要求供應商停止自剛果與盧安達採購（Al Jazeera 2024）。硬體鏈上游的強迫與童工風險與電子產品消費連在一起。",
  "S1-T054", "https://www.aljazeera.com/2024/12/20/why-has-drc-filed-criminal-charges-against-apple-over-conflict-minerals")
e(2025, 2026, "North America", "United States", 38.90, -77.04,
  "美國對 H-1B 新申請加收 10 萬美元 (US $100,000 H-1B fee proclamation)", "policy",
  "labor;talent migration;h-1b;immigration",
  "美國總統川普；國土安全部；國務院；勞工部",
  "2025 年 9 月 19 日公告、9 月 21 日生效：H-1B 申請須附 10 萬美元，為期 12 個月可延長，國土安全部可依國家利益豁免；並要求修訂現行工資標準（白宮 2025）。提高外籍研究與工程人才進入美國的成本。",
  "", "https://www.whitehouse.gov/presidential-actions/2025/09/restriction-on-entry-of-certain-nonimmigrant-workers/")
e(2025, 2025, "East Asia", "China", 39.90, 116.40,
  "中國推出吸引青年科技人才的 K 字簽證 (China K visa for young STEM talent)", "policy",
  "labor;talent migration;visa;china",
  "中國國務院；外籍青年科技人才",
  "2025 年 8 月宣布、10 月 1 日實施，對象為符合條件的外國青年科技人才，申請不需國內雇主或單位邀請（北京市政府 2025）。與美國 H-1B 收緊同時出現，各國競逐 AI 人才。",
  "G3-061", "https://english.beijing.gov.cn/latest/news/202508/t20250815_4173534.html")
e(2019, 2025, "North America", "United States; China", 38.91, -77.04,
  "中國籍頂尖 AI 研究者多數仍留美 (Carnegie tracking of Chinese-origin AI researchers)", "publication",
  "labor;talent migration;ai researchers;china;united states",
  "卡內基國際和平基金會 Matt Sheehan、Sophie Zhuang",
  "追蹤 2019 年在美機構發表 NeurIPS 論文的 100 名中國籍研究者：至 2025 年 87 人仍在美、10 人轉往中國企業或大學、3 人到其他國家（Carnegie 2025）。顯示「回流」敘事與實際流動有落差，美國仍高度依賴中國培養的人才。",
  "G3-061;G3-062", "https://carnegieendowment.org/emissary/2025/12/china-ai-researchers-us-talent-pool")

with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(H)
    for i, r in enumerate(R, 1):
        w.writerow([f"G3-{i:03d}"] + r)
print(len(R))
for i, r in enumerate(R, 1):
    print(f"G3-{i:03d}", r[9].split(';')[0], r[6][:30])
