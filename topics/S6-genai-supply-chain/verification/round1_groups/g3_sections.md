# 第 3 組：H 訓練資料、I 勞動與人才（子產業概述）

> 數字都附資料年份與出處；不同估計並列。蒐集日期 2026-12-17。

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

### H6 資料經紀與資料集市集
介於內容擁有者與模型公司之間的中介層：資料授權新創、資料集平台、標註兼資料供應商。市場規模估計 2024 年約 32 億美元，Surge AI、Scale AI、TELUS International、Appen、Lionbridge 合計 2025 年約佔 59%（GMI，https://www.gminsights.com/industry-analysis/ai-training-dataset-market；其他機構定義不同，數字差距大）。新創被基礎設施巨頭整併：Cloudflare 2026 年 1 月收購英國資料市集 Human Native（https://www.cloudflare.com/press/press-releases/2026/cloudflare-strengthens-content-offering-to-ai-companies-with-acquisition-of-human-native/）。開放端則以 Hugging Face 為中心，2026-12-17 列有 1,187,603 個資料集（https://huggingface.co/datasets），FineWeb 提供約 15 兆 token 的清理網頁資料（2024，https://arxiv.org/abs/2406.17557），但以英文為主。

### H7 在地語言與主權語料
主流模型以英文為主，許多國家與社群自建語料與模型。非洲有草根社群 Masakhane（30 國逾千人，https://www.masakhane.io/）與南非 Lelapa AI，後者的 InkubaLM 只有 19 億 token 的五種非洲語言資料（2024，https://huggingface.co/lelapa/InkubaLM-0.4B）。國家主導的有印度 Bhashini（22 種官方語言，AI4Bharat 負責資料，2022，https://indicnlp.ai4bharat.org/static/documents/DMU_Data_Report_May_2022.pdf）、新加坡 SEA-LION（東南亞語料約 13%、英文約 63%，2024，https://www.context.news/ai/singapore-builds-ai-model-to-represent-southeast-asians）、阿聯 Jais（3,950 億 token 中阿拉伯語 1,160 億，並用機器翻譯補足，2023，https://www.cerebras.ai/press-release/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception）、台灣 TAIDE（瓶頸是取得可商用授權的中文資料，2024，https://technews.tw/2024/04/30/tw-ai-llm-taide/）、挪威國家圖書館（以法定送存館藏訓練，並研究作者補償，https://arxiv.org/abs/2412.09460）。多數仍以美國的 Llama、Gemma 或 Qwen 等基礎模型再訓練；語料選擇也牽涉官方史觀。

### H8 合成資料與蒸餾
人類資料不夠或受限時，業者改用模型生成資料或「蒸餾」別家模型的輸出。工具端有 Nvidia 2025 年以九位數美元收購的 Gretel（https://siliconangle.com/2025/03/19/nvidia-reportedly-acquires-gretel-320m-strengthen-ai-training-tools/）。蒸餾成為中美爭議：2025 年 1 月 Microsoft、OpenAI 調查 DeepSeek 是否透過 API 大量擷取輸出（https://techcrunch.com/2025/01/29/microsoft-probing-whether-deepseek-improperly-used-openais-api/）；2026 年 2 月 Anthropic 稱三家中國實驗室以約 24,000 個帳號進行逾 1,600 萬次互動（單方說法，https://anthropic.com/news/detecting-and-preventing-distillation-attacks）。風險是「模型崩潰」：以 AI 生成資料遞迴訓練會讓分布尾端消失（Nature 2024，https://oatml.cs.ox.ac.uk/publications/202407_Shumailov_ModelCollapse.html），因此反而推高人類資料與舊書的價值。

### H9 評測基準產業
評測基準決定「誰的模型比較好」，已從學術資料集變成有資金、有利益衝突的產業。前史是 ImageNet：2008–2010 年由 Mechanical Turk 工作者標註，資料集逾 1,400 萬張（https://en.wikipedia.org/wiki/ImageNet，待查證）。現在的評測由模型公司出資或與之合作：FrontierMath 的 300 題由 OpenAI 委託並擁有，另留 50 題保留集（2025，https://epoch.ai/blog/openai-and-frontiermath）；美國柏克萊出身的 LMArena 以群眾投票排名，2025 年 4 月 Meta 以未公開的實驗版取得高分引發爭議（https://techcrunch.com/2025/04/11/metas-vanilla-maverick-ai-model-ranks-below-rivals-on-a-popular-chat-benchmark）。出題的數學家、投票的使用者多半無報酬，排名利益歸模型公司。

### H10 著作權訴訟與法制
各國對「拿作品訓練」的法律答案不同，決定了資料在哪裡被取用。美國靠合理使用個案判決：2025 年 Bartz 案認定訓練與掃描購入書籍屬合理使用、盜版不算（https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf），Kadrey 案 Meta 因原告舉證不足勝訴；紐約時報案 2025 年 3 月獲准繼續（https://www.cbsnews.com/news/lawsuit-against-openai-newspaper-copyright）。英國 Getty 案 2025 年 11 月認定模型本身不是侵權複製物（https://www.judiciary.uk/wp-content/uploads/2025/11/Getty-Images-v-Stability-AI.pdf）。日本第 30 條之 4 原則允許「非享受目的」利用（文化廳 2024，https://www.bunka.go.jp/english/policy/copyright/pdf/94055801_01.pdf）；歐盟 2019 年指令允許資料探勘但權利人可退出。印度 ANI 案在德里高等法院審理中（https://cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/ani-media-pvt-ltd-v.-openai-opco-llc）；中國以奧特曼案確立生成服務商的注意義務（https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/ultraman-ai-case-china-defining-copyright-liability-generative-ai-providers-2025-02-18_en）。法制寬鬆地成為訓練地，權利人要跨國才能求償。

## I 層 勞動與人才

### I1 資料標註平台
模型需要人替資料加標籤、評分、修正。平台公司集中在美國（Scale AI 與其 Remotasks、Outlier）、澳洲（Appen）等，工作者分布在肯亞、菲律賓、委內瑞拉、印度等地。2018 年中約 20 萬委內瑞拉人註冊標註平台，Remotasks 稱委國時薪平均略高於 0.9 美元（https://www.technologyreview.com/2022/04/20/1050392/ai-industry-appen-scale-data-labels/）。價值集中在平台：Meta 2025 年以 143 億美元買下 Scale 49% 股份、估值逾 290 億美元（https://scale.com/blog/scale-ai-announces-next-phase-of-company-evolution），平台卻可隨時撤出，例如 2024 年 3 月 Remotasks 停止在肯亞運作（https://citizen.digital/tech/users-unable-to-access-popular-online-gig-site-remotasks-amid-reports-of-kenya-closure-n338360）。中國走國家主導路線：標註市場約 50.8 億元人民幣、近 200 萬名標註員（專家估計，Sixth Tone 2023，https://www.sixthtone.com/news/1014142/across-china%2C-an-unseen-rural-workforce-is-shaping-the-future-of-ai），2025 年發改委目標年複合成長逾 20% 並建標註基地（https://cset.georgetown.edu/publication/china-ndrc-data-labeling-opinions/），貴州目標 2026 年約 2 萬人（https://regional.chinadaily.com.cn/wic/2025-11/16/c_1142977.htm）。

### I2 RLHF 與專家標註
大型語言模型的「人類回饋強化學習」與推理資料，需要醫師、律師、程式設計師、博士生等專家，形成高學歷的零工市場，主要在美國，也招募全球英語人才。Mercor 名冊逾 3 萬名專家、平均時薪逾 85 美元，2025 年 10 月估值 100 億美元（https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/）；Surge AI 據 Bloomberg 2024 年營收約 12 億美元，2025 年估值報導介於 150 億至 250 億美元以上（https://dealroom.co/charts/surge-ai-deep-dive）。與 I1 相比工資高很多，但同樣是按時或按件計酬的承包者，沒有長期雇用保障；平台抽取媒合費（Mercor 按小時收取仲介與媒合費，同上 TechCrunch）。

### I3 內容審核與紅隊
在模型上線前替它看最有害的內容（暴力、性虐待、仇恨），以訓練過濾器；也包括外包的社群內容審核。主要外包商有 Sama（美國／肯亞）、Teleperformance（法國）、Majorel，工作地在肯亞、哥倫比亞、菲律賓等。OpenAI 付 Sama 每小時 12.5 美元，肯亞員工實領約 1.32–2 美元（2021–22，TIME 2023，https://time.com/6247678/openai-chatgpt-kenya-workers/）；哥倫比亞 TikTok 審核員日薪低至 10 美元，Teleperformance 在哥國雇用逾 4.2 萬人（2022，https://time.com/6231625/tiktok-teleperformance-colombia-investigation）。「AI 安全」的心理健康成本由南方外包勞工承擔。

### I4 勞工組織與訴訟
資料勞動者開始組織與發聲。2023 年 5 月 1 日，逾 150 名為 Facebook、TikTok、ChatGPT 工作的外包工作者在奈洛比成立非洲內容審核員工會（https://time.com/6275995/chatgpt-facebook-african-workers-union/）；哥倫比亞 Teleperformance 2023 年簽約保障組工會權。研究與評比工具也在發展：牛津 Fairwork 2023 年評比 15 個雲端工作平台，Scale／Remotasks 只得 1 分、Appen 3 分（滿分 10）（https://www.oii.ox.ac.uk/new-oxford-report-sheds-light-on-labour-malpractices-in-the-remote-work-and-ai-booms/）；DAIR 與 Weizenbaum 研究所的 Data Workers' Inquiry 讓九國五大洲的工作者自己做研究（https://data-workers.org/）。肯亞也有審核員控告 Meta 與 Sama 的訴訟（見 S3-T160）。

### I5 硬體鏈勞工
AI 的實體基礎（晶片、伺服器、手機）同樣依賴底層勞動：上游的礦工、中游的組裝廠工人與移工。富士康鄭州廠所在工業區雇用約 20 萬人，2022 年 11 月工人因獎金跳票與封閉管理抗議遭毆打（https://www.pbs.org/newshour/world/workers-beaten-detained-after-zero-covid-protests-at-chinese-iphone-factory）。上游方面，剛果民主共和國 2024 年 12 月在法國、比利時對 Apple 子公司提刑事告訴，指其供應鏈含東剛果衝突區的錫、鉭、鎢、金（https://www.aljazeera.com/2024/12/20/why-has-drc-filed-criminal-charges-against-apple-over-conflict-minerals）；手工鈷礦與童工見 S1-T054。AI 伺服器組裝與晶圓廠勞工的專門資料本組未能蒐集（見 notes）。

### I6 研究人才流動
頂尖研究人才是最稀缺的「投入」，各國以簽證與人才計畫爭奪。美國仍是主要磁吸地：卡內基追蹤 100 名 2019 年在美發表 NeurIPS 論文的中國籍研究者，2025 年 87 人仍在美、10 人到中國（https://carnegieendowment.org/emissary/2025/12/china-ai-researchers-us-talent-pool）。但美國 2025 年 9 月要求 H-1B 新申請附 10 萬美元（https://www.whitehouse.gov/presidential-actions/2025/09/restriction-on-entry-of-certain-nonimmigrant-workers/），中國同年 10 月推出不需雇主邀請的 K 字簽證吸引外國青年科技人才（https://english.beijing.gov.cn/latest/news/202508/t20250815_4173534.html）。人才培養成本多由來源國（中國、印度等）負擔，研究成果的價值多留在美國企業。
