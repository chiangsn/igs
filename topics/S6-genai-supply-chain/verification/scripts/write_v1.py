import json
P="C:/Users/shunn/AppData/Local/Temp/claude/s/431780844458/scratchpad/v1_verdicts.jsonl"
R=[]
def a(**k): R.append(k)
a(id="S6-T003",verdict="修正",
 outcome="2024 年 2 月印尼最高檢察署公布，PT Timah 特許區 2015–2022 年被用於非法開採，估計環境損害約 271 兆印尼盾（Rp271.06 trillion，約 170 億美元）；嫌犯至 2024 年 4 月增至 21 人，損失總額之後再上修（2024 年 11 月達 332.6 兆印尼盾）。報導指兩島超過一半面積已變成錫礦坑。錫是電子焊料主原料，屬 3TG；開採負擔落在邦加島的土地與海岸。",
 remove_sources=[],add_sources=["https://databoks.katadata.co.id/en/economics-macro/statistics/d639f3d938312fa/this-details-the-rp271-trillion-environmental-damage-caused-by-tin-corruption"],
 checked_urls=["https://globalinitiative.net/analysis/corruption-indonesia-tin-mining/","https://databoks.katadata.co.id/en/economics-macro/statistics/d639f3d938312fa/this-details-the-rp271-trillion-environmental-damage-caused-by-tin-corruption"],
 note="原文「2,710 兆」單位錯誤，應為 271 兆印尼盾（Rp271 trillion）；此數字是環境損害估計，2024 年 2 月公布；21 名嫌犯與「半數以上面積成礦坑」見 Global Initiative。Jakarta Post 403，332.6 兆的上修數字僅見搜尋摘要（Jakarta Post 2024-11-19），未實際打開，可視需要刪除。")
R[-1]["outcome"]=R[-1]["outcome"].replace("，損失總額之後再上修（2024 年 11 月達 332.6 兆印尼盾）","")
R[-1]["note"]="原文「2,710 兆」單位錯誤，應為 271 兆印尼盾（Rp271 trillion）；此數字是環境損害估計，2024 年 2 月公布（databoks）；21 名嫌犯、2015–2022 年、半數以上面積成礦坑見 Global Initiative。Jakarta Post 403。"
a(id="S6-T008",verdict="修正",
 outcome="2023 年 6 月 26 日宣布、2024 年 4 月完成公開收購：官民基金 JIC（產業革新投資機構）以每股 4,350 日圓收購 JSR，應募股份約占 84%、金額約 7,624 億日圓，全部收購總額預估約 9,040 億日圓，JSR 預計 2024 年夏天下市。Nomura 估計 JSR 占全球光阻約 27%，日本企業合計約九成。國家直接持有關鍵材料企業，以保住日本在材料環節的掌控力。",
 remove_sources=[],add_sources=["https://www.sbbit.jp/article/refers/138362","https://eetimes.itmedia.co.jp/ee/spv/2306/26/news194.html"],
 checked_urls=["https://apps.digitimes.com/news/a20240419PD204.html","https://tollbit.theregister.com/2023/06/27/japan_jsr_acquisition/","https://www.sbbit.jp/article/refers/138362","https://eetimes.itmedia.co.jp/ee/spv/2306/26/news194.html"],
 note="「約 7,600 億日圓取得 84%」對應時事通信的 7,624 億日圓（應募部分），全部收購約 9,040 億日圓（宣布時約 9,000 億），已並列；來源未提經產省監督，改寫為官民基金 JIC；84%、27%、九成見 DIGITIMES（九成一句的主詞列舉信越、住友化學、富士軟片，是否含 JSR 語意不明）。")
a(id="S6-T009",verdict="修正",
 outcome="北卡羅來納州 Spruce Pine 由 Sibelco 與 The Quartz Corp 兩家業者生產高純石英，據估全球用於熔融多晶矽的坩堝有 70%–90% 以此地石英製成，也用於太陽能板與光纖。2024 年 9 月底颶風 Helene 來襲前兩家停工，Sibelco 於 2024 年 10 月 10 日宣布恢復生產與出貨（約停工兩週）。單一小鎮集中供應，使一場地方災害牽動全球半導體與太陽能供應鏈；當地居民同時承受災害損失。",
 remove_sources=["https://abcnews.go.com/US/wireStory/north-carolina-town-produces-quartz-needed-tech-products-114411372","https://abcnews.go.com/US/wireStory/north-carolina-maker-high-purity-quartz-back-operating-114699814"],
 add_sources=["https://www.wfdd.org/2024-10-10/north-carolina-maker-of-high-purity-quartz-back-operating-post-helene","https://sibelco.com/en/news/sibelco-restarts-production-and-customer-shipments-at-spruce-pine-following-hurricane-helene"],
 checked_urls=["https://www.wfdd.org/2024-10-10/north-carolina-maker-of-high-purity-quartz-back-operating-post-helene","https://sibelco.com/en/news/sibelco-restarts-production-and-customer-shipments-at-spruce-pine-following-hurricane-helene"],
 note="兩個 ABC 網址 404、Axios 403；AP（WFDD 轉載 2024-10-10）的數字是坩堝 70–90%，「四分之三」在原文是指小鎮與礦業相關的比例，已改；「9 月 26 日停工」無來源支持，改為颶風前停工；Sibelco 新聞稿未寫日期，10 月 10 日取自 AP 發稿日。")
a(id="S6-T014",verdict="修正",
 outcome="味之素增層膜（ABF）是高階晶片載板的絕緣材料，據報導市占約 95%，最接近的對手積水化學僅個位數低段。2026 年 5 月味之素通知載板廠 ABF 膜第三季起漲價約 30%；供應鏈分析估 ABF 缺口 2026 年下半年約 10%、2027 年約 21%，短缺可能延續。由調味料起家的公司成為 AI 晶片的隱形瓶頸。（市占為媒體估計）",
 remove_sources=[],add_sources=[],
 checked_urls=["https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator"],
 note="Tom's Hardware（2026-09-10）支持約 95% 與約 30% 漲價，但積水化學寫「低個位數」而非 5%；「優先供應 AI」「至少 30%」無來源支持，已改；Taiwan News 403。")
a(id="S6-T015",verdict="修正",
 outcome="2013 年 5 月 30 日 ASML 完成收購聖地牙哥的 Cymer，以現金加股票支付（20-F 列現金約 4.44 億歐元、發行約 3,646 萬股價值約 23.47 億歐元），把 DUV 與 EUV 光源技術納入。ASML 年報指此舉為降低 EUV 開發風險、加速導入；EUV 之後成為先進製程唯一可用的微影技術，由 ASML 獨家供應。",
 remove_sources=["https://www.asml.com/en/news/press-releases/asml-completes-acquisition-of-cymer-(48841)"],add_sources=[],
 checked_urls=["https://www.sec.gov/Archives/edgar/data/0000937966/000119312515042676/d737660d20f.htm"],
 note="完成日與理由見 ASML 20-F；20-F 未列「31 億歐元」總額，只有現金與股票兩部分（合計約 28 億歐元，為自行加總），改列兩項；ASML 新聞稿網址已轉址到一般新聞頁。")
a(id="S6-T016",verdict="修正",
 outcome="2016 年 11 月 ASML 宣布以 10 億歐元現金取得蔡司 SMT 24.9% 股權（2017 年 6 月完成）。蔡司 SMT 主要據點在德國 Oberkochen；ASML 2024 年報指蔡司 SMT 是其透鏡、反射鏡、照明器、集光器等關鍵光學元件的唯一供應商，ASML 能生產的微影系統數量受蔡司產能限制。",
 fields={"year_start":"2016"},
 remove_sources=["https://zeiss.com/corporate/en/about-us/past/history/technological-milestones/lithography-optics.html"],
 add_sources=["https://www.sec.gov/Archives/edgar/data/0000937966/000134100416001726/ex99-1.htm","https://www.sec.gov/Archives/edgar/data/937966/000093796625000011/a2024annualreportbasedon.htm"],
 checked_urls=["https://zeiss.com/corporate/en/about-us/past/history/technological-milestones/lithography-optics.html","https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output","https://www.sec.gov/Archives/edgar/data/0000937966/000134100416001726/ex99-1.htm","https://www.sec.gov/Archives/edgar/data/937966/000093796625000011/a2024annualreportbasedon.htm"],
 note="24.9% 與 10 億歐元見 2016-11-03 新聞稿（SEC 6-K）；唯一供應商與產能限制見 ASML 2024 年報（非 2025）；蔡司歷史頁不含這些事實，Tom's Hardware 內文抓不到；「在 Oberkochen 製造 EUV 反射鏡」改為主要據點。2017 年 6 月完成僅見搜尋摘要所引 ASML 文件。")
a(id="S6-T017",verdict="修正",
 outcome="上海微電子是中國主要曝光機廠商，2022 年 12 月 16 日被列入美國實體清單；2023 年中國媒體引述消息稱其將於年底交付首台 28 奈米級曝光機 SSA/800-10W（此前最先進僅 90 奈米），但能否量產未獲證實。中國先進微影仍依賴 ASML 等外國設備，國產化最大缺口在微影。（28 奈米交付狀況待查證）",
 remove_sources=["https://www.wikipedia.org/wiki/Shanghai_Micro_Electronics_Equipment"],
 add_sources=["https://www.govinfo.gov/content/pkg/FR-2022-12-19/html/2022-27151.htm"],
 checked_urls=["https://www.tomshardware.com/news/chinas-first-28nm-capable-scanner-to-be-delivered-by-end-of-2023","https://www.govinfo.gov/content/pkg/FR-2022-12-19/html/2022-27151.htm"],
 note="實體清單日期以聯邦公報（生效 2022-12-16）確認；28 奈米計畫是《證券日報》引匿名消息、非 SMEE 正式聲明，已改寫；SCMP 403；Wikipedia 只當線索。")
a(id="S6-T018",verdict="修正",
 outcome="2024 年 4 月英特爾在奧勒岡州 Hillsboro 完成 ASML TWINSCAN EXE:5000 組裝並開始校正，設備以 250 多箱、43 個貨櫃運送。媒體引 Reuters 估單價約 3.5 億美元；設備成本上升使先進製程更集中於少數大廠。",
 remove_sources=["https://newsroom.intel.com/intel-foundry/intel-foundry-opens-new-frontier-chipmaking"],
 add_sources=["https://siliconangle.com/2024/04/18/intel-completes-assembly-worlds-advanced-euv-lithography-system/"],
 checked_urls=["https://siliconangle.com/2024/04/18/intel-completes-assembly-worlds-advanced-euv-lithography-system/","https://www.tomshardware.com/pc-components/cpus/intel-completes-assembly-of-first-commercial-high-na-euv-chipmaking-tool-as-it-preps-for-14a-process"],
 note="SiliconANGLE（2024-04-18）支持組裝、校正、250 多箱、43 貨櫃，價格為約 3.5 億美元而非 3.8–4 億；一般 EUV 約 1.85 億與「兩倍」無來源支持，刪除；Intel 新聞室網址轉到 404，Tom's Hardware 內文抓不到。")
a(id="S6-T019",verdict="確認",
 remove_sources=[],add_sources=["https://iconnect007.com/article/144853/global-semiconductor-equipment-billings-surged-to-117-billion-in-2024/144850/design"],
 checked_urls=["https://iconnect007.com/article/144853/global-semiconductor-equipment-billings-surged-to-117-billion-in-2024/144850/design"],
 note="SEMI 新聞稿 403，改由 I-Connect007 轉載核對：1,171 億美元、年增 10%、中國 496 億年增 35% 居首、中韓台 74% 全部相符。")
a(id="S6-T020",verdict="修正",
 outcome="北方華創 2024 年營收 298 億人民幣（年增 35.1%）；CINNO 排名由第 8 升至第 6，是唯一進入前十的中國廠商；前五大（ASML、應用材料、Lam、東京威力科創、KLA）合計近 900 億美元。美國管制推動中芯、長江存儲等採用國產蝕刻與沉積設備（待查證）。",
 remove_sources=[],add_sources=["https://www.yicai.com/news/102591238.html"],
 checked_urls=["https://m.thepaper.cn/newsDetail_forward_30298973","https://www.trendforce.com/news/2025/01/23/news-chinese-semiconductor-equipment-manufacturers-set-new-records/","https://www.yicai.com/news/102591238.html"],
 note="營收 298.38 億、年增 35.14% 見第一財經（年報）；排名與前五大見澎湃（CINNO）；「CINNO 數據顯示營收」改為營收出自年報；中芯、長江存儲一句在可開啟來源中找不到，加待查證；SCMP 403。")
a(id="S6-T021",verdict="修正",
 outcome="ASML 機台物料成本約 80% 由供應商製造（ASML 2023）。2025 年報導 VDL 在新加坡、越南設廠，Neways 2025 年 5 月在馬來西亞開廠並把含美國零件的模組移出中國；ASML 與 MIDA 簽意向書擴展非關鍵零件供應。地緣政治推動荷蘭供應鏈東移。（供應商家數約 5,000 待查證）",
 remove_sources=[],add_sources=[],
 checked_urls=["https://www.techzine.eu/news/infrastructure/133009/asml-chain-moves-en-masse-to-southeast-asia-a-sign-of-things-to-come","https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain","https://www.asml.com/en/company/sustainability/responsible-supply-chain"],
 note="Techzine（2025-07-14）支持 VDL、Neways、MIDA；Neways 的「5 月」未寫年份，依發稿日推為 2025；ASML 頁支持 80%，但兩頁都沒有約 5,000 家供應商，改標待查證。")
a(id="S6-T023",verdict="修正",
 outcome="2006 年 11 月 NVIDIA 發表 CUDA，讓 GPU 可做通用運算，2007 年 6 月釋出 CUDA Toolkit 1.0。2012 年 AlexNet 以兩張 NVIDIA GPU 訓練。NVIDIA（2026）稱逾 1,100 萬開發者使用 CUDA、提供逾 1,000 個 CUDA-X 函式庫，軟體生態成為其護城河。",
 remove_sources=["https://www.eweek.com/networking/nvidia-launches-new-architecture-for-its-graphics-chips/"],
 add_sources=["https://developer.nvidia.com/cuda-toolkit-archive"],
 checked_urls=["https://blogs.nvidia.com/blog/20-years-cuda/","https://developer.nvidia.com/cuda-toolkit-archive"],
 note="NVIDIA 部落格（2026-11-16）支持 2006 年 11 月、AlexNet、1,100 萬、1,000+；CUDA 1.0 日期見 Toolkit 封存頁；「隨 GeForce 8800 GTX」無可開啟來源（eWeek 403），刪除。")
a(id="S6-T026",verdict="修正",
 outcome="2023 年 TechInsights 拆解華為 Mate 60 Pro，確認麒麟 9000S 由中芯第二代 7 奈米（N+2）製程生產，晶粒 107 平方毫米；顯示中國在無法取得 EUV 的情況下仍推進到 7 奈米級。中芯 2025 年第二季代工市占 5.1%（TrendForce）。",
 remove_sources=[],add_sources=["https://www.trendforce.com/presscenter/news/20250901-12691.html"],
 checked_urls=["https://www.techinsights.com/blog/techinsights-finds-smic-7nm-n2-huawei-mate-60-pro","https://www.tomshardware.com/news/huaweis-new-mystery-7nm-chip-from-chinese-fab-defies-us-sanctions","https://www.trendforce.com/presscenter/news/20250901-12691.html"],
 note="N+2、107 mm² 見 TechInsights，5.1% 見 TrendForce；TechInsights 頁無發布日期、Tom's 內文抓不到，「9 月」無法確認，改為 2023 年。")
a(id="S6-T028",verdict="修正",
 outcome="台灣 ASIC 設計服務公司世芯 2024 年營收 16.2 億美元（年增 65.4%），北美客戶占 86%（2023 年 63%）、HPC 與 AI 應用占 93%。這類公司幫雲端業者把晶片設計落地到台積電製程，是 NVIDIA 以外的另一條 AI 晶片路徑；另一家同業為台積電轉投資的創意電子。",
 remove_sources=["https://taipeitimes.com/News/biz/archives/2024/03/02/2003814312"],
 add_sources=["https://markets.financialcontent.com/postgazette/article/gnwcq-2025-3-28-alchip-technologies-sets-2024-financial-records"],
 checked_urls=["https://taipeitimes.com/News/biz/archives/2024/03/02/2003814312","https://markets.financialcontent.com/postgazette/article/gnwcq-2025-3-28-alchip-technologies-sets-2024-financial-records"],
 note="2025-03-28 公司新聞稿（GlobeNewswire 轉載）支持 16.2 億、65.4%、86%、93%；Taipei Times 為 2023 年財報，與 2024 數字不符，移除；StreetInsider 403。創意電子一句未另查。")
a(id="S6-T029",verdict="修正",
 outcome="亞利桑那第一座廠 2024 年第四季以 N4 製程量產；2024 年 11 月獲《晶片法》最高 66 億美元補助。2025 年 3 月加碼 1,000 億美元使總額達 1,650 億美元，2026 年 7 月再加碼 1,000 億美元至 2,650 億美元。代工市占：台積電 2025 年第二季 70.2%（TrendForce）。（良率與台灣相當待查證）",
 remove_sources=[],
 add_sources=["https://pr.tsmc.com/english/news/3210","https://www.nist.gov/news-events/news/2024/11/biden-harris-administration-announces-chips-incentives-award-tsmc-arizona","https://www.tsmc.com/static/abouttsmcaz/index.htm"],
 checked_urls=["https://www.tomshardware.com/tech-industry/tsmcs-arizona-fab-21-mass-produces-4nm-chips-at-a-higher-price-than-taiwan","https://www.phoenix.gov/newsroom/ced-news/tsmc-announces-additional--100-billion-investment-in-arizona.html","https://www.trendforce.com/presscenter/news/20250901-12691.html","https://pr.tsmc.com/english/news/3210","https://www.nist.gov/news-events/news/2024/11/biden-harris-administration-announces-chips-incentives-award-tsmc-arizona","https://www.tsmc.com/static/abouttsmcaz/index.htm"],
 note="1,650 億見台積電 2025-03-04 新聞稿；phoenix.gov 頁其實是 2026-07-16 再加碼至 2,650 億的公告；66 億見 NIST（2024-11-15）；Q4 2024 N4 量產見台積電亞利桑那頁；良率說法在可開啟來源中找不到（Tom's 內文抓不到），加待查證。")
a(id="S6-T030",verdict="修正",
 outcome="JASM 2024 年 2 月開幕、2024 年 12 月全面量產；日本政府補助兩座廠合計約 1.2 兆日圓（第一廠 4,760 億、第二廠 7,320 億）。JASM 承諾回補超過 100% 的地下水，2025 年第一廠取水約 250 萬噸（縣的年上限 310 萬噸），但居民仍擔心地下水汙染（含 PFAS）與枯竭，並於 2026 年 10 月在工廠附近集會。",
 remove_sources=[],
 add_sources=["https://www.khan.co.kr/en/article/202611100623037","https://english.adnkronos.com/2025/12/25/tsmc-kumamoto-plant-leaves-water-concerns/"],
 checked_urls=["https://www.digitimes.com/news/a20240226VL206.html","https://www.khan.co.kr/en/article/202611100623037","https://english.adnkronos.com/2025/12/25/tsmc-kumamoto-plant-leaves-water-concerns/"],
 note="補助 1.208 兆與「超過 100% 回補」見 DIGITIMES（2024-02-26，提及開幕典禮但未寫 24 日）；250 萬噸／310 萬噸與集會見京鄉新聞（2026-11，引每日新聞）；2024 年 12 月全面運轉見 Adnkronos；insideHPC SSL 錯誤、Japan Times 403，「2 月 24 日」改為 2 月。集會年份依京鄉新聞發稿時間推為 2026 年。")
a(id="S6-T039",verdict="修正",
 outcome="2025 年 7 月 18 日 Rapidus 宣布千歲 IIM-1 廠開始 2 奈米 GAA 試產，首批測試晶圓已進入電性測試；目標 2027 財年量產。日本政府 2026 年 4 月再追加 6,315 億日圓，時事通信稱 2022 財年以來累計支援約 2.454 兆日圓（Reuters 引經產省為 2.354 兆）；富士通、IBM 日本預期將來委託生產，但尚無確定客戶。",
 remove_sources=["https://www.nippon.com/en/news/yjj2026041100344"],
 add_sources=["https://www.nationthailand.com/news/world/40064957","https://www.arabnews.jp/en/business/article_167983/"],
 checked_urls=["https://www.trendforce.com/news/2025/07/18/news-rapidus-unveils-2nm-progress-prototypes-begin-euv-exposure-done-3-months-after-delivery/","https://www.nationthailand.com/news/world/40064957","https://www.arabnews.jp/en/business/article_167983/"],
 note="TrendForce 只寫進入電性測試，未說「達預期電性」，已改；2.454 兆見 Nation Thailand 轉載時事通信（2026-04-11），Reuters（Arab News 轉載）作 2.354 兆，兩數並列；nippon.com 網址 404。")
a(id="S6-T041",verdict="修正",
 outcome="2025 年 10 月日月光與 ADI 簽約收購其 1994 年啟用的檳城峇六拜廠（逾 68 萬平方英尺），預計 2026 年上半年完成；日月光在馬來西亞的廠房面積預期由約 100 萬平方英尺增至約 340 萬平方英尺（含 2025 年 2 月啟用的檳城第五廠）。日月光是全球最大封測廠（市占數字待查證）。",
 remove_sources=["https://en.wikipedia.org/wiki/ASE_Group"],add_sources=[],
 checked_urls=["https://www.trendforce.com/news/2025/10/22/news-chip-packaging-giant-ase-to-acquire-adis-penang-plant-expand-southeast-asia-footprint-by-1h26/","https://www.trendforce.com/news/2023/09/06/news-ase-penang-factory-expansion-targets-revenue-doubling/"],
 note="TrendForce 支持簽約、1994、峇六拜、1H26；面積成長原文連結到第五廠而非單靠收購，已改寫；「檳城是全球最大封測聚落之一」與 Gartner 19% 在可開啟來源中找不到，前者刪除、後者標待查證；Wikipedia 只當線索移除。")
a(id="S6-T043",verdict="修正",
 outcome="1988 年 12 月 14 日啟用，長近 6,000 公里，可同時承載約 4 萬通電話，約為前代銅纜十倍；2002 年停用，2025 年起被打撈回收。光纖海纜從此取代衛星成為洲際網路主幹，今天約 95% 洲際流量走海纜。（前史）",
 remove_sources=[],add_sources=["https://www.submarinenetworks.com/en/nv/insights/recovery-of-the-world-s-first-fiber-optic-submarine-cable-across-an-ocean-tat-8"],
 checked_urls=["https://99percentinvisible.org/episode/672-transatlantic-fiber-optic-expialidocious/","https://www.submarinenetworks.com/en/nv/insights/recovery-of-the-world-s-first-fiber-optic-submarine-cable-across-an-ocean-tat-8"],
 note="99% Invisible 支持 4 萬通、十倍、2002 停用、約 95%；Submarine Networks 支持 1988-12-14、近 6,000 公里、2025 年開始回收；「5,846 公里」無可開啟來源，改為近 6,000 公里；ETHW 與 Nokia 403。")
a(id="S6-T048",verdict="修正",
 outcome="鴻海董事長劉揚偉 2024 年 5 月稱其 AI 伺服器全球市佔將由 30%（2023）升到 40%；DigiTimes 引經濟部稱台灣廠商占全球 AI 伺服器出貨逾 90%（另有台灣生產全球 83% 伺服器的說法，待查證）。TrendForce 估 2024 年全球伺服器出貨約 1,365 萬台，AI 伺服器約占 12.1%（約 165 萬台）。能做 Nvidia 整櫃伺服器的只有少數廠商，組裝高度集中在台灣企業。",
 remove_sources=["https://www.malaymail.com/news/money/2024/05/31/foxconn-eyes-40pc-global-ai-server-market-share/137408"],
 add_sources=["https://techxplore.com/news/2024-05-foxconn-eyes-percent-global-ai.html","https://apps.digitimes.com/news/a20240327PD203.html"],
 checked_urls=["https://techxplore.com/news/2024-05-foxconn-eyes-percent-global-ai.html","https://apps.digitimes.com/news/a20240327PD203.html","https://iconnect007.com/article/139823/global-server-shipments-expected-to-increase-by-205-in-2024-with-ai-servers-accounting-for-around-121/139820/design"],
 note="鴻海 30%→40% 見 TechXplore（2024-05-31）；90% 是 DigiTimes 引經濟部（2024-03-27），原文把來源顛倒；83% 只見 Tom's/Yahoo 轉述，兩者都 403，標待查證；165.5 萬是 13.654 百萬 × 12.1% 推算，改寫推算方式；Malay Mail 403（不一定失效，可保留）。")
R[-1]["remove_sources"]=[]
R[-1]["note"]=R[-1]["note"].replace("；Malay Mail 403（不一定失效，可保留）","；Malay Mail、Yahoo 403，未移除")
a(id="S6-T049",verdict="修正",
 outcome="美超微 2023 年 11 月稱在美、台、荷、馬的機櫃整合廠可月產 5,000 櫃，2024 年在馬來西亞興建多棟廠房；2024 年 11 月台灣媒體傳出因公司財務風波暫緩擴建，美超微則稱馬來西亞廠仍將於 2024 年底開始生產出貨，兩方說法不一。",
 remove_sources=[],add_sources=[],
 checked_urls=["https://www.supermicro.com/en/pressreleases/supermicro-expands-global-manufacturing-footprint-increasing-worldwide-rack-scale","https://tollbit.theregister.com/2024/06/19/supermicro_liquid_cooled_facilities/","https://www.trendforce.com/news/2024/11/13/news-supermicro-reaffirms-unchanged-expansion-plans-for-malaysia-plant-cites-strong-order-demand/"],
 note="三個來源都能開啟且相符（新聞稿 2023-11-09 有 5,000 櫃；The Register 2024-06-19 有馬來西亞多棟廠房；TrendForce 2024-11-13 有延後傳聞與公司回應），去掉待查證；「兩方說法不一」本身已有來源。")
a(id="S6-T050",verdict="修正",
 outcome="中國廠商在 AI 用 800G 以上光模組占重要地位，TechInsights 稱中際旭創為高速光模組的主要全球供應商。TrendForce（2025 年 12 月）估全球 800G 以上光模組出貨由 2025 年 2,400 萬支升至 2026 年近 6,300 萬支。旭創在泰國設廠供應北美以降低美中管制風險（待查證）；各家對中國廠商市佔的估計差異大（待查證）。",
 remove_sources=["https://newsletter.semianalysis.com/p/nvidias-optical-ascent-1b-revenue"],
 add_sources=["https://www.trendforce.com/presscenter/news/20251208-12823.html"],
 checked_urls=["https://www.techinsights.com/blog/china-zhongji-innolights-dual-surge-accelerating-16t-mass-production-and-5b-ipo-blueprint","https://newsletter.semianalysis.com/p/nvidias-optical-ascent-1b-revenue","https://www.trendforce.com/presscenter/news/20251208-12823.html"],
 note="TrendForce 新聞稿支持 2,400 萬→近 6,300 萬；SemiAnalysis 未說旭創占 Nvidia 過半（反而說 800G 首波 Nvidia 選了別家），移除；23.4% 與泰國廠的來源（曼谷商業新聞）403，保留待查證。")
a(id="S6-T053",verdict="修正",
 outcome="台達泰國 2025 年 8 月表示，AI 相關產品（網通與資料中心電源設備）已占最近一季銷售 42%，預期年底達一半，執行長預期未來數年維持兩位數成長。電源與散熱是 GPU 機櫃中台灣廠商的另一個強項。（2024 年規劃在泰新建四座廠待查證）",
 fields={"year_start":"2024"},
 remove_sources=["https://www.nationthailand.com/business/40069801","https://www.deltathailand.com/en/corporate-detail/15/272/Delta-Future-Industry-Summit-2024"],
 add_sources=["https://aitopics.org/doc/news:0BBECEC9"],
 checked_urls=["https://www.nationthailand.com/business/40069801","https://www.deltathailand.com/en/corporate-detail/15/272/Delta-Future-Industry-Summit-2024","https://aitopics.org/doc/news:0BBECEC9"],
 note="42% 與年底過半見 Japan Times（2025-08-14，AITopics 轉載）；Nation Thailand 頁現為 2026 年峰會報導、台達峰會頁也都沒有四座新廠或「個位數到兩位數」，移除並把四座廠標待查證；Japan Times 原址 403。")
a(id="S6-T062",verdict="修正",
 outcome="微軟、Google、亞馬遜在克雷塔羅州科隆市投入約 100 億美元建資料中心（Context，2024）；當地乾旱已逾兩年，微軟取得每年 2,500 萬公升地下水權，相當科隆市公共與都市用水配額的 24%。業者與州政府拒絕公開資料中心用水量。（全州約 120 億美元投資與州政府免除環評待查證）",
 remove_sources=[],add_sources=[],
 checked_urls=["https://www.context.news/ai/thirsty-data-centres-spring-up-in-water-poor-mexican-town"],
 note="Context（2024-09-06 更新）支持 100 億、乾旱逾兩年、2,500 萬公升 24%、不公開用水量；120 億與免環評都不在文中，標待查證；BHRRC 頁 403。")
a(id="S6-T064",verdict="修正",
 outcome="2021 年底發改委先公布內蒙古、寧夏、甘肅、貴州為首批國家算力樞紐，2022 年 2 月正式啟動「8 大樞紐、10 大集群」，把不需低延遲的運算移往電力與土地便宜的西部。官方未公布總投資；Jamestown 引資料稱至 2024 年 8 月政府投入 440 億人民幣（約 60 億美元），帶動投資逾 2,000 億人民幣。",
 remove_sources=[],add_sources=[],
 checked_urls=["https://en.people.cn/n3/2022/0220/c90000-9960400.html","https://www.sixthtone.com/news/1010207","https://jamestown.org/program/energy-and-ai-coordination-in-the-eastern-data-western-computing-plan/"],
 note="人民網（2022-02-20）支持 8 樞紐 10 集群與正式啟動；Sixth Tone 只說「去年底」首批四個西部樞紐，未寫 12 月，改為 2021 年底；TechRadar 61 億未查到，改用 Jamestown 的 440 億人民幣（約 60 億美元）並去掉待查證。")
a(id="S6-T065",verdict="修正",
 outcome="Wood Mackenzie 估 2025 年美國電力變壓器短缺 30%、配電變壓器短缺 10%；2025 年第二季電力變壓器交期平均 128 週、升壓變壓器 143–144 週（Wood Mackenzie 原文 143，EEPower 引述 144）。資料中心與電網搶同一批設備，交期拉長、成本上漲。（高壓斷路器 2023 年底交期約 151 週待查證）",
 remove_sources=[],add_sources=[],
 checked_urls=["https://www.woodmac.com/news/opinion/mind-the-gap-tackling-supply-chain-challenges-in-the-electric-td-sector/","https://www.eenews.net/articles/data-center-surge-is-driving-up-transformer-costs/","https://eepower.com/market-insights/transformer-supply-chain-woes-persist-as-energy-demand-grows/"],
 note="30%／10% 見 EEPower 引 Wood Mackenzie；128 週兩處相符，升壓變壓器 Wood Mackenzie 原文 143 週、EEPower 144 週，並列；151 週斷路器三個來源都沒有，標待查證。")
with open(P,"w",encoding="utf-8") as f:
    for r in R:
        r.setdefault("fields",{})
        f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(R))
from collections import Counter; print(Counter(r["verdict"] for r in R))
