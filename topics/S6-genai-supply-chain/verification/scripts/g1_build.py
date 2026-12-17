import csv, sys

out = sys.argv[1]
H = ["id","year_start","year_end","region","country","lat","lon","name","type","issue","actors","outcome","linked_ids","sources"]

R = []
def e(ys, ye, region, country, lat, lon, name, typ, issue, actors, outcome, linked, sources, sub):
    R.append(dict(year_start=ys, year_end=ye, region=region, country=country, lat=lat, lon=lon, name=name,
                  type=typ, issue=issue, actors=actors, outcome=outcome, linked_ids=linked,
                  sources=" ; ".join(sources), _sub=sub))

# ---------- A1 採礦 ----------
e(1954, 2026, "East Asia", "China", 41.78, 109.97,
  "白雲鄂博礦與包頭尾礦湖 (Bayan Obo mine and Baotou tailings lake)", "institution",
  "materials;rare earths;mining;pollution;china",
  "包頭鋼鐵集團（包鋼）；內蒙古自治區政府",
  "包鋼 1954 年成立，開採白雲鄂博鐵礦並回收全球最大的稀土礦床；選礦與精煉廢料排入包頭郊外約 10 平方公里的尾礦湖（1950 年代末起使用，含放射性釷）。IEEE Spectrum（2026）指白雲鄂博一般年份供應全球近一半稀土礦；稀土的價值流向下游，汙染留在包頭。CorpWatch（2025）報導包鋼計畫再投入 20 億人民幣擴建尾礦設施。",
  "", ["https://spectrum.ieee.org/china-rare-earth-minerals",
       "https://www.corpwatch.org/article/baotou-iron-steel-expand-vast-toxic-lake-dump-inner-mongolia-rare-earths-complex"], "A1")

e(1952, 2002, "North America", "United States", 35.48, -115.53,
  "美國 Mountain Pass 稀土礦的興衰 (Rise and fall of Mountain Pass rare earth mine)", "institution",
  "materials;rare earths;mining;united states;history",
  "Molybdenum Corporation of America（Molycorp）；Unocal；Chevron",
  "1949 年發現、1952 年開始小規模生產，1960 年代為彩色電視提供銪而擴產；依 MP Materials 公司沿革，1965–1995 年供應全球大部分稀土，2002 年停採。產業重心之後轉向中國，說明稀土「中國主導」是 1990 年代後才形成的格局。",
  "", ["https://mpmaterials.com/history/",
       "https://en.wikipedia.org/wiki/Mountain_Pass_mine"], "A1")

e(2021, 2026, "Southeast Asia", "Myanmar; China", 25.87, 98.13,
  "緬甸克欽邦重稀土開採擴張 (Heavy rare earth mining boom in Kachin State, Myanmar)", "other",
  "materials;rare earths;mining;conflict;myanmar;pollution",
  "克欽第一特區親軍方民兵；克欽獨立組織（KIO）；中國加工業者；Global Witness",
  "Global Witness（2024-05）指克欽第一特區礦點 2021–2023 年增加四成以上，緬甸輸往中國的重稀土氧化物由 2021 年 19,500 噸增至 2023 年 41,700 噸、貿易值約 14 億美元，是全球最大的重稀土來源。開採用化學溶劑汙染水源與農地；價值經中國分離廠進入全球磁鐵供應鏈，負擔留在克欽。",
  "", ["https://globalwitness.org/en/press-releases/new-investigation-reveals-alarming-expansion-heavy-rare-earth-mining-myanmar-and-devastating-cost-communities-and-environment",
       "https://www.globalwitness.org/en/campaigns/natural-resource-governance/myanmars-poisoned-mountains/"], "A1")

e(2025, 2026, "North America", "United States", 35.48, -115.53,
  "美國國防部入股 MP Materials 並設稀土價格下限 (US DoD equity stake and price floor for MP Materials)", "policy",
  "materials;rare earths;industrial policy;united states;magnets",
  "美國國防部；MP Materials",
  "2025 年 7 月國防部以 4 億美元購入 MP Materials 優先股，加上認股權後可達約 15%，成為最大股東；並保證 10 年 NdPr 氧化物每公斤 110 美元價格下限（當時中國市價約 60 美元以下），承購新磁鐵廠 100% 產量，另提供 1.5 億美元貸款。國家直接承擔價格風險，以建立中國以外的稀土供應。",
  "", ["https://fas.org/publication/unpacking-dod-and-mp-partnership/",
       "https://www.energypolicy.columbia.edu/mp-materials-deal-marks-a-significant-shift-in-us-rare-earths-policy"], "A1")

e(2025, 2026, "Sub-Saharan Africa", "Democratic Republic of the Congo", -10.72, 25.47,
  "剛果民主共和國鈷出口禁令與配額制 (DRC cobalt export ban and quota system)", "policy",
  "governance;cobalt;export controls;drc;mining",
  "剛果民主共和國戰略礦產市場管理局（ARECOMS）；鈷礦企業；手工採礦者",
  "因價格跌至九年低點，剛果 2025 年 2 月暫停鈷出口，同年 10 月 16 日改行配額：2026 年全年 96,600 噸（IEA 資料）。2026 年 11 月底再度全面暫停出貨。剛果約占全球鈷礦產量四分之三，生產國首度用出口管制爭取定價權；手工礦工擔心收入受衝擊。",
  "S1-T054", ["https://www.iea.org/policies/28969-temporary-suspension-of-cobalt-export-from-the-democratic-republic-of-congo",
              "https://www.iea.org/policies/29138-drc-arecoms-decision-no-0042025-cobalt-quota-system",
              "https://www.spglobal.com/energy/en/news-research/latest-news/metals/112326-drc-temporarily-suspends-cobalt-exports",
              "https://www.timeslive.co.za/news/africa/2026-12-02-drc-artisanal-cobalt-miners-fear-deeper-hardship-as-export-ban-takes-effect/"], "A1")

e(2023, 2026, "Latin America & Caribbean", "Panama; Canada", 8.83, -80.64,
  "巴拿馬 Cobre Panamá 銅礦合約違憲與停產 (Cobre Panamá copper mine ruled unconstitutional and closed)", "lawsuit",
  "materials;copper;mining;protest;panama",
  "巴拿馬最高法院；First Quantum Minerals；環保與社會運動團體",
  "2023 年 10 月新合約引發巴拿馬多年來最大規模抗議；11 月 28 日最高法院一致裁定 20 年特許合約違憲，政府 12 月下令關閉。該礦約占巴拿馬 GDP 5%。顯示銅（電網、資料中心所需）的供給受在地民主與環境爭議牽動。",
  "", ["https://www.pbs.org/newshour/world/panamas-supreme-court-declares-20-year-contract-for-canadian-copper-mine-unconstitutional",
       "https://www.aljazeera.com/economy/2023/11/30/panama-celebrates-court-order-to-cancel-mine-even-as-business-is-hit",
       "https://news.mongabay.com/2023/11/panama-copper-mine-to-close-after-supreme-court-rules-concession-unconstitutional/"], "A1")

e(2015, 2024, "Southeast Asia", "Indonesia", -2.13, 106.11,
  "印尼邦加勿里洞非法錫礦與 PT Timah 貪腐案 (Illegal tin mining and PT Timah corruption case, Bangka Belitung)", "lawsuit",
  "materials;tin;mining;corruption;indonesia",
  "印尼最高檢察署；國營 PT Timah；冶煉廠與收購商",
  "2024 年 3 月印尼最高檢察署指 PT Timah 特許區 2015–2022 年被用於非法開採，估計國家損失（含環境損害）2,710 兆印尼盾（約 170 億美元），陸續列出 21 名嫌犯。報導指島上大片土地已變成錫礦坑。錫是焊料主原料，屬 3TG；開採負擔落在邦加島的土地與海岸。",
  "", ["https://www.thejakartapost.com/indonesia/2024/03/30/ago-uncovers-massive-corruption-in-indonesias-tin-sector",
       "https://globalinitiative.net/analysis/corruption-indonesia-tin-mining/"], "A1")

e(2010, 2026, "Sub-Saharan Africa", "Democratic Republic of the Congo; United States", -1.68, 29.22,
  "美國陶德-法蘭克法第 1502 條衝突礦產揭露規則 (Dodd-Frank Section 1502 conflict minerals rule)", "policy",
  "governance;3tg;conflict minerals;drc;disclosure",
  "美國國會；美國證券交易委員會（SEC）；電子業企業",
  "2010 年法案第 1502 條要求使用錫、鉭、鎢、金（3TG）的上市公司揭露是否來自剛果及鄰國；SEC 於 2012 年 8 月 22 日通過規則。電子業從此須追溯冶煉廠來源；GAO 2025 年報告仍在評估規則對剛果東部暴力的影響。",
  "S1-T054", ["https://www.sec.gov/rules-regulations/2012/08/conflict-minerals",
              "https://files.gao.gov/reports/GAO-25-107018/index.html"], "A1")

# ---------- A2 精煉與分離 ----------
e(2010, 2010, "East Asia", "Japan; China", 35.68, 139.69,
  "中日釣魚台撞船事件後稀土對日出貨中斷 (China's rare earth shipment halt to Japan after Senkaku incident)", "policy",
  "governance;rare earths;export controls;japan;china",
  "中國政府；日本稀土進口商；中國稀土貿易商",
  "2010 年 9 月中國漁船與日本海上保安廳船艦相撞、船長被扣後，日本業者自 9 月 21 日起回報對日稀土出貨受阻，約 9 月 29 日恢復；中國否認有禁令。當時日本約進口中國稀土出貨的一半。學者對這是政治報復還是全球配額削減仍有爭論，但此事成為稀土「武器化」的代表案例。",
  "", ["https://phys.org/news/2010-09-traders-china-halts-rare-earth.amp",
       "https://eastasiaforum.org/2013/08/18/did-china-really-ban-rare-earth-metals-exports-to-japan/"], "A2")

e(2012, 2015, "Global", "China; United States; Japan", 46.21, 6.14,
  "WTO 中國稀土、鎢、鉬出口限制案 (WTO dispute on China's rare earth, tungsten and molybdenum export restrictions, DS431/432/433)", "lawsuit",
  "governance;rare earths;wto;export controls;trade",
  "WTO 爭端解決機構；美國；歐盟；日本；中國",
  "美、歐、日 2012 年 3 月控告中國稀土、鎢、鉬出口關稅與配額；專家小組 2014 年 3 月、上訴機構 2014 年 8 月裁定中國違規，駁回其「保育資源、保護環境」的抗辯。中國 2015 年 5 月向 WTO 表示已取消相關措施。",
  "", ["https://www.wto.org/english/tratop_e/dispu_e/cases_e/ds431_e.htm",
       "https://ustr.gov/issue-areas/enforcement/dispute-settlement-proceedings/wto-dispute-settlement/pending-wto-disputes-1"], "A2")

e(2023, 2026, "Global", "China", 39.90, 116.40,
  "中國對鎵、鍺實施出口管制 (China's export controls on gallium and germanium)", "policy",
  "governance;gallium;germanium;export controls;china",
  "中國商務部；海關總署",
  "2023 年 8 月 1 日起，8 項鎵、6 項鍺物項出口須申請許可（商務部公告 2023 年第 23 號），時間緊接荷蘭宣布限制先進晶片設備出口。當時中國占全球鎵產量 95% 以上、鍺約 67%。鎵、鍺是鋁、鋅精煉的副產品，用於化合物半導體與光纖。",
  "S3-T161", ["https://www.iea.org/policies/17893-announcement-on-the-implementation-of-export-control-of-items-related-to-gallium-and-germanium",
              "https://www.npr.org/2023/07/04/1185940293/china-imposes-export-controls-on-two-metals-used-in-semiconductors-and-solar-pan"], "A2")

e(2024, 2025, "North America", "United States; China", 38.90, -77.04,
  "中國原則上禁止鎵、鍺、銻、超硬材料出口美國 (China bans gallium, germanium and antimony exports to the US)", "policy",
  "governance;gallium;germanium;antimony;export controls",
  "中國商務部；美國商務部工業與安全局（BIS）",
  "2024 年 12 月 3 日，美國公布第三輪晶片管制、將 140 家企業列入清單的隔天，中國商務部公告 2024 年第 46 號，原則上不許可鎵、鍺、銻、超硬材料出口美國。銻出口自 2024 年 9 月限制後中國出貨下降 97%、價格上漲約 200%。2025 年 11 月起暫停執行至 2026 年 11 月。",
  "S3-T159", ["https://www.pbs.org/newshour/world/china-bans-exports-to-u-s-of-key-high-tech-materials-in-response-to-chip-sanctions",
              "https://www.csis.org/analysis/china-imposes-its-most-stringent-critical-minerals-export-restrictions-yet-amidst",
              "https://www.pillsburylaw.com/a/web/oTMwFMStqGaqYLVRdkHW3g/china-suspends-export-controls.pdf"], "A2")

e(2025, 2026, "Global", "United States; China", 39.90, 116.40,
  "中國 2025 年 4 月中重稀土出口管制 (China's April 2025 export controls on medium and heavy rare earths)", "policy",
  "governance;rare earths;export controls;magnets;china",
  "中國商務部；海關總署",
  "2025 年 4 月 4 日起，釤、釓、鋱、鏑、鎦、鈧、釔 7 種中重稀土及含這些元素的永磁材料出口需許可（公告 2025 年第 18 號），作為對美國關稅的反制。4 月稀土出口月減 15.6%。此管制在 2025 年 11 月的停火協議後仍維持。",
  "", ["https://english.mofcom.gov.cn/Policies/AnnouncementsOrders/art/2025/art_0dd87cbee7b045bf93fabe6ab2faceee.html",
       "https://www.csis.org/analysis/consequences-chinas-new-rare-earths-export-restrictions",
       "https://www.iea.org/policies/26796-export-controls-on-certain-medium-and-heavy-rare-earth-items"], "A2")

e(2025, 2026, "Global", "United States; China", 39.90, 116.40,
  "中國 2025 年 10 月擴大稀土管制與「0.1% 規則」及其暫停 (China's October 2025 rare earth controls, 0.1% rule and suspension)", "policy",
  "governance;rare earths;export controls;extraterritoriality;china",
  "中國商務部；美國政府",
  "2025 年 10 月 9 日中國公告擴大管制，包括對含中國稀土價值達 0.1% 以上的外國產品主張管轄（類似美國外國直接產品規則），並將稀土技術、鋰電池材料納管。11 月川習會後宣布暫停一年至 2026 年 11 月 10 日，但 4 月的許可制仍在。",
  "", ["https://www.pillsburylaw.com/en/news-and-insights/china-suspends-export-controls-certain-critical-minerals-related-items.html",
       "https://www.europarl.europa.eu/thinktank/en/document/EPRS_ATA(2025)779220",
       "https://www.tomshardware.com/tech-industry/semiconductors/china-suspends-rare-earth-export-control-measures-easing-key-flashpoint-in-us-china-trade-war-one-year-reprieve-allows-for-trade-talks-with-the-u-s-to-continue"], "A2")

e(2025, 2025, "Southeast Asia", "Malaysia; Australia", 3.97, 103.38,
  "Lynas 在馬來西亞產出中國以外首批分離重稀土 (Lynas produces first separated heavy rare earths outside China in Malaysia)", "technology",
  "materials;rare earths;refining;malaysia;australia",
  "Lynas Rare Earths；日本、美國、歐洲客戶",
  "2025 年 5 月 Lynas 宣布在馬來西亞關丹廠產出氧化鏑，成為中國以外首家商業化重稀土分離業者，產線年分離能力最多 1,500 噸，鋱預計 6 月接續。分析師提醒其礦石重稀土含量低、產量有限。關丹廠過去曾因放射性廢料引發在地抗爭。",
  "S1-T111;S1-T096", ["https://www.argusmedia.com/en/news-and-insights/latest-market-news/2689170-lynas-produces-separated-heavy-rare-earths-in-malaysia",
                      "https://www.malaymail.com/news/money/2025/05/23/lynas-achieves-rare-earth-milestone-in-malaysia-with-first-commercial-dysprosium-production-challenging-chinas-dominance/177893"], "A2")

e(2021, 2026, "East Asia", "China; United States", 43.83, 87.62,
  "新疆多晶矽與強迫勞動進口禁令 (Xinjiang polysilicon and US forced labor import restrictions)", "policy",
  "materials;polysilicon;forced labor;xinjiang;uflpa",
  "美國勞工部；美國海關；新疆多晶矽企業；Wacker；Hemlock",
  "2021 年 6 月美國勞工部把多晶矽列入強迫勞動產品清單，指全球最多 45% 太陽能級多晶矽來自新疆；2022 年《維吾爾強迫勞動預防法》（UFLPA）把多晶矽列為優先執法產業。美國半導體協會（2022）主張新疆多晶矽純度不足晶片級，晶片級由德國 Wacker 與美國 Hemlock 供應約四分之三。",
  "", ["https://www.dol.gov/newsroom/releases/ILAB/ILAB20210624",
       "https://www.semiconductors.org/wp-content/uploads/2022/04/SIA-Comments-to-DHS-on-UFLPA.pdf",
       "https://www2.itif.org/2025-china-polysilicon.pdf"], "A2")

# ---------- A3 特殊原料 ----------
e(2022, 2022, "Europe", "Ukraine; Russia", 46.48, 30.72,
  "俄烏戰爭使烏克蘭半導體級氖氣停產 (Russia's invasion halts Ukrainian semiconductor-grade neon output)", "war",
  "materials;neon;war;lithography;ukraine",
  "Ingas（馬立波）；Cryoin（敖德薩）；晶片製造商",
  "2022 年 2 月戰爭爆發後，供應約 45–54% 半導體級氖氣的 Ingas 與 Cryoin 停產（路透估計，另有分析認為比例較低），Ingas 所在的馬立波遭圍城。氖是微影用準分子雷射的氣體；Cryoin 稱高純氖價格自 2021 年 12 月起上漲達 500%；Bain 估晶片商與供應商各有 3–12 個月庫存，短期衝擊有限。",
  "", ["https://www.usitc.gov/publications/332/executive_briefings/ebot_decarlo_goodman_ukraine_neon_and_semiconductors.pdf",
       "https://www.cnbc.com/2022/03/25/russia-ukraine-war-laser-neon-shortage-threatens-semiconductor-industry.html"], "A3")

e(2024, 2024, "North America", "United States", 35.92, -82.06,
  "颶風 Helene 使 Spruce Pine 高純石英停產 (Hurricane Helene halts Spruce Pine high-purity quartz)", "disaster",
  "materials;quartz;disaster;north carolina;supply chain",
  "Sibelco；The Quartz Corp；Spruce Pine 社區",
  "北卡羅來納州 Spruce Pine 兩家業者生產全球四分之三以上高純石英（用於晶圓製程坩堝與太陽能）。2024 年 9 月 26 日颶風前停工，Sibelco 約 10 天後恢復生產。單一小鎮集中供應，使一場地方災害牽動全球半導體與太陽能供應鏈；當地居民同時承受災害損失。",
  "", ["https://abcnews.go.com/US/wireStory/north-carolina-town-produces-quartz-needed-tech-products-114411372",
       "https://abcnews.go.com/US/wireStory/north-carolina-maker-high-purity-quartz-back-operating-114699814",
       "https://www.axios.com/local/charlotte/2024/10/01/hurricane-helene-tech-chip-shortage-spruce-pine-quartz-supply"], "A3")

e(2026, 2026, "Middle East & North Africa", "Qatar; South Korea; Iran", 25.91, 51.55,
  "伊朗攻擊卡達 Ras Laffan 造成氦氣斷供 (Iranian strikes on Ras Laffan disrupt Qatar's helium supply)", "war",
  "materials;helium;war;qatar;semiconductors",
  "QatarEnergy；伊朗；三星；SK 海力士；台積電",
  "2026 年 2 月底至 3 月，伊朗無人機與飛彈攻擊卡達 Ras Laffan 工業城，約占全球 30–38% 的氦氣供應停擺，業者稱修復需數年。南韓 2025 年 64.7% 氦氣進口來自卡達，受衝擊最大；台灣來源較分散（約三成來自卡達）。氦是晶圓製程不可缺的特用氣體。",
  "", ["https://www.tomshardware.com/tech-industry/qatar-helium-shutdown-puts-chip-supply-chain-on-a-two-week-clock",
       "https://www.trendforce.com/news/2026/03/23/news-under-qatars-shadow-helium-crunch-hits-south-korea-harder-putting-samsung-sk-hynix-tsmc-in-spotlight/",
       "https://fortune.com/2026/03/21/iran-war-helium-shortage-qatar-chip-supply-chains-ai-boom/"], "A3")

# ---------- A4 半導體材料 ----------
e(2019, 2023, "East Asia", "South Korea; Japan", 37.57, 126.98,
  "日本對韓國半導體材料出口管制 (Japan's export controls on semiconductor materials to South Korea)", "policy",
  "governance;photoresist;hydrogen fluoride;export controls;japan;south korea",
  "日本經濟產業省；南韓政府；三星；SK 海力士",
  "2019 年 7 月 4 日起，日本對韓出口氟化氫、氟化聚醯亞胺、光阻改為個別許可，8 月再把韓國移出白名單；韓方視為對強徵工判決的報復。2019 年 1–5 月南韓分別有 44%、94%、92% 依賴日本。韓國推動材料國產化；2023 年 3 月日本解除管制，7 月恢復白名單。",
  "", ["https://jiia.repo.nii.ac.jp/record/1100/files/20190717An%20Update%20of%20Licensing%20Policies%20and%20Procedures%20on%20Export%20Controls%20for%20South%20Korea.pdf",
       "https://www.japantimes.co.jp/news/2019/08/30/business/japan-exports-hydrogen-fluoride-south-korea/",
       "https://www.asiae.co.kr/en/article/2023062714541710537"], "A4")

e(2023, 2024, "East Asia", "Japan", 35.68, 139.69,
  "日本官方基金收購光阻大廠 JSR (State-backed JIC takes over photoresist maker JSR)", "policy",
  "materials;photoresist;industrial policy;japan",
  "產業革新投資機構（JIC）；日本經濟產業省；JSR",
  "2023 年 6 月宣布、2024 年 4 月完成：經產省監督的 JIC 以約 7,600 億日圓取得 JSR 約 84% 股份並下市。Nomura 估計 JSR 占全球光阻約 27%，日本企業合計約九成。國家直接持有關鍵材料企業，以保住日本在材料環節的掌控力。",
  "", ["https://apps.digitimes.com/news/a20240419PD204.html",
       "https://www.theregister.com/2023/06/27/japan_jsr_acquisition/"], "A4")

e(2025, 2025, "North America", "United States; Taiwan", 33.64, -96.61,
  "環球晶德州謝爾曼 12 吋晶圓廠開幕 (GlobalWafers opens 300mm wafer plant in Sherman, Texas)", "institution",
  "materials;silicon wafers;chips act;united states;taiwan",
  "環球晶圓；美國商務部",
  "2025 年 5 月環球晶在德州謝爾曼的 12 吋矽晶圓廠開幕，獲《晶片法》最高 4.06 億美元補助，並宣布再加碼 40 億美元，美國總投資達 75 億美元，是美國唯一的 12 吋晶圓廠。全球矽晶圓由日商 SUMCO 與信越約占一半（TrendForce 2024）。",
  "S3-T155", ["https://evertiq.com/design/2025-05-21-globalwafers-opens-texas-wafer-plant-announces-major-expansionr",
              "https://www.commerce.gov/news/press-releases/2022/06/globalwafers-selects-sherman-texas-new-semiconductor-silicon-wafer-site",
              "https://www.tomshardware.com/tech-industry/semiconductors/micron-takes-a-500-million-position-in-americas-only-300mm-wafer-plant"], "A4")

e(2026, 2026, "East Asia", "Japan", 35.53, 139.70,
  "AI 需求造成味之素 ABF 載板材料短缺與漲價 (AI demand tightens Ajinomoto ABF film supply)", "other",
  "materials;abf;substrates;ai chips;japan",
  "味之素；載板廠；AI 晶片設計公司",
  "味之素增層膜（ABF）是高階晶片載板的絕緣材料，市占約 95%（積水化學約 5%）。2026 年報導其優先供應 AI 與高規產品、考慮漲價至少 30%，供需失衡預料延續到 2027 年。由調味料起家的公司成為 AI 晶片的隱形瓶頸。（市占為媒體估計，待查證）",
  "", ["https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-abf-substrates-in-data-center-silicon-in-2026-solving-the-supply-crunch-and-material-wall-beneath-every-ai-accelerator",
       "https://www.taiwannews.com.tw/en/news/6359120"], "A4")

# ---------- B1 微影 ----------
e(2013, 2013, "North America", "United States; Netherlands", 32.72, -117.16,
  "ASML 收購光源廠 Cymer (ASML completes acquisition of Cymer)", "other",
  "equipment;lithography;euv;light source;merger",
  "ASML；Cymer",
  "2013 年 5 月 30 日 ASML 完成收購聖地牙哥的 Cymer（約 31 億歐元），把 DUV 與 EUV 光源技術納入。ASML 年報指此舉為降低 EUV 開發風險、加速導入；EUV 之後成為先進製程唯一可用的微影技術，由 ASML 獨家供應。",
  "", ["https://www.asml.com/en/news/press-releases/asml-completes-acquisition-of-cymer-(48841)",
       "https://www.sec.gov/Archives/edgar/data/0000937966/000119312515042676/d737660d20f.htm"], "B1")

e(2016, 2026, "Europe", "Germany; Netherlands", 48.78, 10.10,
  "ASML 入股蔡司 SMT 與 EUV 光學獨家供應 (ASML stake in Carl Zeiss SMT and exclusive EUV optics supply)", "institution",
  "equipment;lithography;euv;optics;germany",
  "ASML；Carl Zeiss SMT",
  "2016 年 ASML 取得蔡司 SMT 24.9% 股權。蔡司在德國 Oberkochen 製造 EUV 用的反射鏡與照明系統；據報導 ASML 2025 年報指蔡司是其透鏡、反射鏡等關鍵光學元件的唯一供應商，蔡司產能直接限制 ASML 能出幾台 EUV。",
  "", ["https://zeiss.com/corporate/en/about-us/past/history/technological-milestones/lithography-optics.html",
       "https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output"], "B1")

e(2024, 2024, "North America", "United States; Netherlands", 45.54, -122.94,
  "英特爾裝機首台商用 High-NA EUV 曝光機 (Intel installs first commercial High-NA EUV scanner)", "technology",
  "equipment;lithography;high-na euv;intel",
  "英特爾；ASML",
  "2024 年 4 月英特爾在奧勒岡州 Hillsboro 完成 ASML TWINSCAN EXE:5000 組裝並開始校正，設備以 250 多箱、43 個貨櫃運送。媒體估單價約 3.8–4 億美元，約為一般 EUV（約 1.85 億美元）的兩倍；設備成本上升使先進製程更集中於少數大廠。",
  "", ["https://newsroom.intel.com/intel-foundry/intel-foundry-opens-new-frontier-chipmaking",
       "https://www.tomshardware.com/pc-components/cpus/intel-completes-assembly-of-first-commercial-high-na-euv-chipmaking-tool-as-it-preps-for-14a-process"], "B1")

e(2024, 2024, "East Asia", "China; Netherlands", 51.42, 5.40,
  "荷蘭擴大 ASML 浸潤式 DUV 出口許可 (Netherlands expands export licensing for ASML DUV immersion tools)", "policy",
  "governance;lithography;export controls;netherlands;china",
  "荷蘭政府；ASML；中國晶圓廠",
  "2024 年 9 月 7 日起，荷蘭把 ASML 1970i、1980i 浸潤式 DUV 的出口許可權由美國收回自管，與美國 2023 年的管制對齊（2000i 以上機型自 2023 年 9 月已需許可）。荷方稱個案審查、非禁令；中國表示不滿。",
  "S3-T161", ["https://www.asml.com/en/news/press-releases/2024/dutch-governments-updated-export-license-requirement",
              "https://nltimes.nl/2024/09/06/netherlands-tightens-export-restrictions-microchip-machines-mainly-targeting-asml"], "B1")

# ---------- B2 沉積、蝕刻、量測 ----------
e(2023, 2023, "East Asia", "China; Japan", 35.68, 139.69,
  "日本管制 23 項半導體製造設備出口 (Japan restricts exports of 23 types of chipmaking equipment)", "policy",
  "governance;equipment;export controls;japan;china",
  "日本經濟產業省；東京威力科創等設備商",
  "經產省 2023 年 5 月公告、7 月 23 日生效，將清洗、成膜、熱處理、曝光、蝕刻、檢測等 23 項設備列為出口須許可，適用所有目的地，實際上配合美荷限制對中國出口。東京威力科創 2024 年第三季營收約 46.9% 來自中國。",
  "S3-T159;S3-T161", ["https://www.iea.org/policies/19951-export-controls-on-items-for-the-manufacturing-of-semiconductors",
                      "https://www.csis.org/analysis/csis-translation-updated-japanese-export-controls-high-performance-semiconductor"], "B2")

e(2024, 2024, "East Asia", "China", 31.23, 121.47,
  "中國 2024 年設備採購 496 億美元創新高 (China's record US$49.6 billion chip equipment spending in 2024)", "other",
  "equipment;investment;china;semi",
  "SEMI；中國晶圓廠；應用材料、Lam、東京威力科創、KLA、ASML",
  "SEMI 統計 2024 年全球半導體設備銷售 1,171 億美元（年增 10%），中國年增 35% 達 496 億美元，連續居首；中、韓、台合計 74%。管制前的搶購與國產替代，使中國同時是美日荷設備商最大客戶與管制對象。",
  "", ["https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-surged-to-117-billion-dollars-in-2024-semi-reports"], "B2")

e(2024, 2025, "East Asia", "China; United States", 38.90, -77.04,
  "美國 2024 年 12 月管制 24 類設備與 HBM (US December 2024 controls on 24 equipment types and HBM)", "policy",
  "governance;equipment;hbm;export controls;entity list",
  "美國商務部工業與安全局（BIS）；中國設備與晶片企業",
  "2024 年 12 月 2 日 BIS 新增 24 類半導體製造設備、3 類軟體的管制，限制向中國出口高頻寬記憶體（HBM），並把 140 個實體（含中國、日本、南韓、新加坡）列入實體清單。是 2022 年 10 月管制後第三輪擴大。",
  "S3-T159", ["https://bis.gov/press-release/commerce-strengthens-export-controls-restrict-chinas-capability-produce-advanced-semiconductors-military",
              "https://www.federalregister.gov/documents/2024/12/05/2024-28267/additions-and-modifications-to-the-entity-list-removals-from-the-validated-end-user-veu-program"], "B2")

# ---------- B3 零組件 ----------
e(2026, 2026, "Southeast Asia", "Malaysia; United States", 5.41, 100.33,
  "MKS 檳城超級中心工廠開幕 (MKS opens Supercenter Factory in Penang)", "institution",
  "equipment;components;subsystems;malaysia;penang",
  "MKS；馬來西亞投資發展局（MIDA）",
  "2026 年 6 月 20 日，設備子系統與零組件供應商 MKS 在檳城開設 17 英畝的超級中心工廠，投資逾 4 億令吉，全部完工後預計創造 1,000 多個工作，支援全球晶圓製造設備需求。檳城從封測延伸到設備零組件。",
  "", ["https://www.mida.gov.my/media-release/mks-celebrates-opening-of-supercenter-factory-in-malaysia-strengthening-semiconductor-manufacturing-capabilities/"], "B3")

e(2025, 2025, "Southeast Asia", "Singapore; Vietnam; Malaysia; Netherlands", 1.35, 103.82,
  "ASML 供應商群聚移往東南亞 (ASML's suppliers expand en masse to Southeast Asia)", "other",
  "equipment;components;supply chain;netherlands;southeast asia",
  "ASML；VDL ETG；Neways；AAE；NTS；Frencken；馬來西亞投資發展局（MIDA）",
  "ASML 機台零件多由供應商製造（約占物料成本 80%，ASML 2023），夥伴約 5,000 家。2025 年報導 VDL 在新加坡、越南設廠，Neways 2025 年 5 月在馬來西亞開廠並把含美國零件的模組移出中國；ASML 與 MIDA 簽意向書擴展非關鍵零件供應。地緣政治推動荷蘭供應鏈東移。",
  "", ["https://www.techzine.eu/news/infrastructure/133009/asml-chain-moves-en-masse-to-southeast-asia-a-sign-of-things-to-come",
       "https://www.asml.com/company/stories/2023/6-ingredients-robust-supply-chain"], "B3")

# ---------- B4 中國國產設備 ----------
e(2022, 2023, "East Asia", "China; United States", 31.20, 121.60,
  "上海微電子列入美國實體清單與 28 奈米曝光機計畫 (SMEE added to US Entity List and its 28nm scanner plan)", "policy",
  "equipment;lithography;entity list;china",
  "上海微電子裝備（SMEE）；美國商務部",
  "上海微電子是中國主要曝光機廠商，2022 年 12 月被列入美國實體清單；2023 年表示年底交付首台 28 奈米級曝光機，但量產能力未獲證實。中國最先進的微影仍依賴 ASML DUV，國產化最大缺口在微影。（28 奈米交付狀況待查證）",
  "", ["https://www.tomshardware.com/news/chinas-first-28nm-capable-scanner-to-be-delivered-by-end-of-2023",
       "https://www.scmp.com/tech/tech-war/article/3166285/us-china-tech-war-shanghai-company-heart-beijings-semiconductor-self",
       "https://www.wikipedia.org/wiki/Shanghai_Micro_Electronics_Equipment"], "B4")

e(2024, 2025, "East Asia", "China", 39.90, 116.40,
  "北方華創躋身全球前六大設備商 (Naura becomes world's sixth-largest chip equipment maker)", "other",
  "equipment;etching;deposition;china;localization",
  "北方華創；中芯國際；長江存儲",
  "CINNO 數據顯示北方華創 2024 年營收 298 億人民幣（年增 35.1%），排名由第 8 升至第 6，是唯一進入前十的中國廠商；前五大（ASML、應用材料、Lam、東京威力科創、KLA）合計約 900 億美元。美國管制推動中芯、長江存儲等採用國產蝕刻與沉積設備。",
  "", ["https://www.scmp.com/tech/big-tech/article/3302104/chinas-naura-climbs-ranks-worlds-top-chipmaking-equipment-suppliers",
       "https://m.thepaper.cn/newsDetail_forward_30298973",
       "https://www.trendforce.com/news/2025/01/23/news-chinese-semiconductor-equipment-manufacturers-set-new-records/"], "B4")

# ---------- C1 EDA 與 IP ----------
e(2020, 2020, "Europe", "Switzerland; United States", 47.37, 8.54,
  "RISC-V 基金會遷往瑞士 (RISC-V Foundation relocates to Switzerland)", "institution",
  "chips;risc-v;open source;switzerland;export controls",
  "RISC-V International；華為、阿里巴巴等中國會員",
  "因擔心美中貿易戰下的技術限制，RISC-V 基金會會員一致決議由美國德拉瓦遷至瑞士，2020 年以 RISC-V International 在瑞士登記。開放指令集成為中國降低對 Arm、x86 依賴的選項；有估計中國占 RISC-V 核心出貨約一半（Asia Times 2025 估計）。",
  "", ["https://www.eetasia.com/news/article/Trade-War-Concerns-Push-RISC-V-to-Move-HQ",
       "https://riscv.org/about/",
       "https://asiatimes.com/2025/03/china-all-in-on-risc-v-open-source-chip-design/"], "C1")

e(2020, 2022, "Europe", "United Kingdom; Japan; United States", 52.21, 0.12,
  "NVIDIA 收購 Arm 案告吹 (NVIDIA's acquisition of Arm collapses)", "other",
  "chips;arm;ip;merger;antitrust",
  "NVIDIA；軟銀；Arm；美國 FTC；英國 CMA；歐盟",
  "軟銀 2016 年以約 320 億美元收購英國 Arm；2020 年 9 月同意以 400 億美元賣給 NVIDIA，遭美國 FTC 提告與英歐審查，2022 年 2 月 7 日宣布終止。Arm 維持中立授權商地位，其指令集授權幾乎所有手機晶片與多數雲端自研 CPU。",
  "", ["https://nvidianews.nvidia.com/news/nvidia-and-softbank-group-announce-termination-of-nvidias-acquisition-of-arm-limited",
       "https://www.npr.org/2022/02/08/1079206347/arm-nvidia-deal-softbank-computer-chip",
       "https://www.cnbc.com/2022/02/08/softbank-plans-to-take-arm-public-after-nvidia-takeover-deal-collapses.html"], "C1")

e(2025, 2025, "East Asia", "China; United States", 31.23, 121.47,
  "美國限制並解除對中國 EDA 軟體出口 (US restricts, then lifts, EDA software exports to China)", "policy",
  "governance;eda;export controls;china;rare earths",
  "美國商務部工業與安全局（BIS）；Synopsys；Cadence；Siemens EDA",
  "2025 年 5 月底 BIS 要求 EDA 三巨頭出口中國需許可；7 月初作為稀土協議的交換條件撤銷。Synopsys、Cadence 中國營收約占 16% 與 12%；Omdia 指三家 2024 年合占中國 EDA 市場 78%。EDA 與稀土成為互換籌碼。",
  "", ["https://www.tomshardware.com/tech-industry/semiconductors/white-house-lifts-chip-design-export-ban-on-china-in-exchange-for-rare-earth-materials-compromise-export-licences-for-eda-software-sales-no-longer-required",
       "https://news.siemens.com/en-us/siemens-eda-china-update",
       "https://omdia.tech.informa.com/om129004/china-semiconductor-market-brief--march-2025"], "C1")

# ---------- C2 AI 晶片設計 ----------
e(2025, 2025, "East Asia", "China; United States", 39.90, 116.40,
  "美國要求 NVIDIA H20 出口中國需許可 (US requires license for NVIDIA H20 exports to China)", "policy",
  "governance;ai chips;export controls;nvidia;china",
  "美國政府；NVIDIA；AMD",
  "2025 年 4 月美國通知 NVIDIA，專為中國設計的 H20 出口需許可且無限期適用，AMD MI308 同樣受限。NVIDIA 原估提列 55 億美元，後實際為 45 億美元，另有 25 億美元 H20 營收無法出貨。同年夏天美方又改口允許出售。",
  "S3-T159", ["https://techcrunch.com/2025/04/15/us-government-imposes-license-requirement-on-nvidia-h20-exports",
              "https://www.scmp.com/news/world/united-states-canada/article/3306680/nvidia-expects-us55-billion-hit-us-targets-chips-sent-china"], "C2")

e(2025, 2025, "East Asia", "China; United States", 39.90, 116.40,
  "中國勸阻企業採購 NVIDIA 晶片並進行反壟斷調查 (China discourages purchases of NVIDIA chips and finds antitrust violation)", "policy",
  "governance;ai chips;nvidia;antitrust;china",
  "國家網信辦；國家市場監管總局；字節跳動；阿里巴巴；騰訊；NVIDIA",
  "2025 年 8 月中國向企業發出通知，不鼓勵使用 H20（特別是政府相關用途）；9 月據報網信辦要求字節、阿里停止測試與訂購 RTX Pro 6000D，市場監管總局同週初步認定 NVIDIA 收購 Mellanox 違反反壟斷法。中國從被管制方轉為主動限制採購，推升國產晶片需求。",
  "", ["https://news.bloomberglaw.com/international-trade/china-urges-firms-not-to-use-nvidia-h20-chips-in-new-guidance",
       "https://www.aljazeera.com/economy/2025/8/12/china-raises-concerns-over-nvidias-h20-chips-with-local-firms-report",
       "https://www.asiae.co.kr/en/article/2025091809205974319"], "C2")

e(2025, 2026, "East Asia", "China", 31.23, 121.47,
  "華為公布昇騰晶片三年路線圖與超節點 (Huawei unveils Ascend roadmap and Atlas SuperPoDs)", "technology",
  "chips;ai chips;huawei;ascend;china",
  "華為",
  "2025 年 9 月華為全聯接大會公布昇騰 950（2026）、960（2027）、970（2028）路線圖，並推出 8,192 顆 NPU 的 Atlas 950 超節點，宣稱自製 HBM。報導估華為 AI 處理器營收 2025 年約 75 億美元、2026 年預期約 120 億美元。被列實體清單後，華為走向自建完整 AI 算力體系。",
  "S3-T151", ["https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech",
              "https://theregister.com/2025/09/18/huawei_ascend_roadmap/",
              "https://www.tomshardware.com/tech-industry/huawei-expects-12-billion-in-ai-chip-revenue-this-year-as-nvidias-china-market-share-hits-zero"], "C2")

e(2025, 2026, "North America", "United States", 37.42, -122.08,
  "Google 第七代 TPU Ironwood 與雲端自研晶片潮 (Google's Ironwood TPU and the hyperscaler custom chip wave)", "technology",
  "chips;asic;tpu;broadcom;hyperscalers",
  "Google；Broadcom；Amazon（Annapurna Labs）；Microsoft；Meta",
  "Google 2025 年推出第七代 TPU Ironwood，主打推論；TPU 自 2014 年起與 Broadcom 合作設計。Amazon 已部署逾 100 萬顆 Trainium，Microsoft 有 Maia、Meta 有 MTIA。媒體估 Broadcom 占客製 AI 加速器市場七成以上，NVIDIA 仍約占 AI 晶片 70%（2026 估計）。",
  "", ["https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/",
       "https://www.tomshardware.com/tech-industry/semiconductors/custom-ai-asics-examined-from-broadcom-to-mtia"], "C2")

e(2024, 2024, "East Asia", "Taiwan; United States", 25.03, 121.56,
  "世芯 2024 年營收創新高、北美 AI 客戶占 86% (Alchip's record 2024 revenue driven by North American AI ASICs)", "other",
  "chips;asic;design services;taiwan",
  "世芯電子；北美雲端客戶；台積電",
  "台灣 ASIC 設計服務公司世芯 2024 年營收 16.2 億美元（年增 65.4%），北美客戶占 86%、HPC 與 AI 應用占 93%。這類公司幫雲端業者把晶片設計落地到台積電製程，是 NVIDIA 以外的另一條 AI 晶片路徑；另一家同業為台積電轉投資的創意電子。",
  "", ["https://www.streetinsider.com/Globe+Newswire/Alchip+Technologies+Sets+2024+Financial+Records/24563259.html",
       "https://taipeitimes.com/News/biz/archives/2024/03/02/2003814312"], "C2")

# ---------- C3 軟體生態 ----------
e(2006, 2007, "North America", "United States", 37.35, -121.95,
  "NVIDIA 推出 CUDA 平台 (NVIDIA introduces CUDA)", "technology",
  "chips;cuda;software;gpu computing;history",
  "NVIDIA",
  "2006 年 11 月 NVIDIA 隨 GeForce 8800 GTX 發表 CUDA，讓 GPU 可做通用運算，2007 年 6 月釋出 CUDA 1.0。2012 年 AlexNet 以兩張 NVIDIA GPU 訓練。NVIDIA（2026）稱逾 1,100 萬開發者使用 CUDA、提供逾 1,000 個函式庫，軟體生態成為其護城河。",
  "", ["https://blogs.nvidia.com/blog/20-years-cuda/",
       "https://www.eweek.com/networking/nvidia-launches-new-architecture-for-its-graphics-chips/"], "C3")

e(2025, 2025, "East Asia", "China", 22.54, 114.06,
  "華為開源昇騰 CANN 軟體堆疊 (Huawei open-sources its CANN software stack for Ascend)", "technology",
  "chips;software;open source;huawei;cuda alternatives",
  "華為；中國 AI 模型與硬體開發者；AMD（ROCm）",
  "2025 年華為宣布開源昇騰處理器的 CANN 運算架構，以對抗 NVIDIA 封閉的 CUDA 生態；分析認為要追上 CUDA 的支援度仍需數年。阿里平頭哥、AMD ROCm 也在推動替代方案，但開發者轉換成本（改寫程式、效能不確定）很高。",
  "", ["https://www.tomshardware.com/tech-industry/artificial-intelligence/huawei-is-making-its-ascend-ai-gpu-software-toolkit-open-source-to-better-compete-against-cuda",
       "https://www.artificialintelligence-news.com/news/huawei-nvidia-cann-cuda-open-source-challenge/"], "C3")

# ---------- C4 晶圓代工 ----------
e(2024, 2026, "North America", "United States; Taiwan", 33.75, -112.13,
  "台積電亞利桑那廠量產與投資擴至 1,650 億美元 (TSMC Arizona begins volume production; investment rises to US$165bn)", "institution",
  "chips;foundry;tsmc;chips act;united states",
  "台積電；美國商務部；鳳凰城市政府",
  "亞利桑那第一座廠 2024 年第四季以 N4 製程量產，良率與台灣相當；獲《晶片法》最高 66 億美元補助。2025 年 3 月加碼 1,000 億美元使總額達 1,650 億美元，2026 年再加碼至 2,650 億美元。代工市占：台積電 2025 年第二季 70.2%（TrendForce）。",
  "S3-T155;S3-T120", ["https://www.tomshardware.com/tech-industry/tsmcs-arizona-fab-21-mass-produces-4nm-chips-at-a-higher-price-than-taiwan",
                      "https://www.phoenix.gov/newsroom/ced-news/tsmc-announces-additional--100-billion-investment-in-arizona.html",
                      "https://www.trendforce.com/presscenter/news/20250901-12691.html"], "C4")

e(2024, 2026, "East Asia", "Japan; Taiwan", 32.86, 130.80,
  "台積電熊本 JASM 開幕與地下水爭議 (TSMC's JASM fab in Kumamoto opens amid groundwater concerns)", "institution",
  "chips;foundry;tsmc;water;japan",
  "台積電；日本先進半導體製造（JASM）；日本經濟產業省；熊本縣菊陽町居民",
  "JASM 2024 年 2 月 24 日開幕、年底量產；日本政府補助兩座廠合計約 1.2 兆日圓。JASM 承諾 100% 回補地下水，2025 年取水約 250 萬噸（縣上限 310 萬噸），但居民仍擔心地下水汙染與枯竭並集會抗議。",
  "S3-T120", ["https://insidehpc.com/2024/02/tsmc-opens-jasm-chip-fab-subsidiary-in-japan",
              "https://japantimes.co.jp/environment/2024/11/17/sustainability/kumamoto-water-semiconductors",
              "https://www.digitimes.com/news/a20240226VL206.html"], "C4")

e(2024, 2027, "Europe", "Germany; Taiwan", 51.05, 13.74,
  "台積電德勒斯登 ESMC 動土 (ESMC breaks ground in Dresden)", "institution",
  "chips;foundry;tsmc;eu chips act;germany",
  "台積電；Bosch；Infineon；NXP；德國政府；歐盟執委會",
  "2024 年 8 月 20 日台積電與 Bosch、Infineon、NXP（各持 10%）合資的 ESMC 在德勒斯登動土，總投資約 100 億歐元，同日歐盟核准德國 50 億歐元國家補助，是《歐洲晶片法》最大案。主要做 28/22 及 16/12 奈米製程，預計 2027 年投產。",
  "", ["https://pr.tsmc.com/english/news/3169",
       "https://digital-strategy.ec.europa.eu/en/news/commission-approves-eu5-billion-german-state-aid-measure-support-esmc-setting-new-semiconductor"], "C4")

e(2025, 2027, "East Asia", "Japan", 42.82, 141.65,
  "Rapidus 北海道千歲 2 奈米試產 (Rapidus begins 2nm prototyping in Chitose, Hokkaido)", "program",
  "chips;foundry;2nm;industrial policy;japan",
  "Rapidus；日本經濟產業省；資訊處理推進機構（IPA）",
  "2025 年 7 月 18 日 Rapidus 宣布千歲 IIM-1 廠開始 2 奈米 GAA 試產，原型達預期電性；目標 2027 財年量產。日本政府截至 2026 年累計支援約 2.454 兆日圓，客戶仍是主要未知數。",
  "", ["https://www.trendforce.com/news/2025/07/18/news-rapidus-unveils-2nm-progress-prototypes-begin-euv-exposure-done-3-months-after-delivery/",
       "https://www.nippon.com/en/news/yjj2026041100344"], "C4")

e(2023, 2024, "East Asia", "China", 31.20, 121.60,
  "華為 Mate 60 Pro 採用中芯 7 奈米麒麟 9000S (Huawei Mate 60 Pro uses SMIC 7nm Kirin 9000S)", "technology",
  "chips;foundry;smic;huawei;export controls",
  "華為；中芯國際（SMIC）；TechInsights",
  "2023 年 9 月 TechInsights 拆解確認麒麟 9000S 由中芯第二代 7 奈米（N+2）製程生產，晶粒 107 平方毫米；顯示中國在無法取得 EUV 的情況下仍推進到 7 奈米級。中芯 2025 年第二季代工市占 5.1%（TrendForce）。",
  "S3-T151", ["https://www.techinsights.com/blog/techinsights-finds-smic-7nm-n2-huawei-mate-60-pro",
              "https://www.tomshardware.com/news/huaweis-new-mystery-7nm-chip-from-chinese-fab-defies-us-sanctions"], "C4")

# ---------- C5 記憶體 ----------
e(2024, 2026, "East Asia", "South Korea", 37.27, 127.44,
  "SK 海力士量產 HBM3E 並主導 HBM 市場 (SK hynix begins HBM3E volume production and leads HBM market)", "technology",
  "chips;memory;hbm;south korea",
  "SK 海力士；三星；美光",
  "SK 海力士 2024 年 3 月 19 日宣布量產 HBM3E、月底出貨客戶（美光 2024 年 2 月也宣布量產）。Counterpoint 估 HBM 營收市占：2025 年第二季 SK 海力士 64%、三星 15%、美光 21%；2026 年第三季變為 44%、35%、21%。HBM 使記憶體成為 AI 加速器的關鍵瓶頸。",
  "S3-T113", ["https://news.skhynix.com/sk-hynix-begins-volume-production-of-industry-first-hbm3e/",
              "https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share",
              "https://investors.micron.com/news-releases/news-release-details/micron-commences-volume-production-industry-leading-hbm3e"], "C5")

e(2026, 2028, "East Asia", "Japan; United States", 34.43, 132.74,
  "美光廣島 DRAM／HBM 廠擴建動土 (Micron breaks ground on Hiroshima fab expansion)", "institution",
  "chips;memory;hbm;subsidies;japan",
  "美光；日本經濟產業省",
  "2026 年 7 月 4 日美光在廣島動工 1.5 兆日圓（約 93 億美元）擴建，經產省承諾補助最多 5,000 億日圓；廣島是美光首片 HBM 晶圓的產地，設備預計 2028 年下半年進駐。日本以補助吸引美系記憶體廠在本土擴產。",
  "", ["https://www.trendforce.com/news/2026/07/06/news-micron-breaks-ground-on-hiroshima-fab-expansion-scaling-1%ce%b3-dram-and-hbm-output-as-equipment-set-for-2h28/",
       "https://www.trendforce.com/news/2024/05/28/news-micron-reportedly-set-to-build-new-dram-plant-in-hiroshima-japan-operational-expected-by-end-of-2027/"], "C5")

e(2025, 2026, "East Asia", "China", 31.82, 117.23,
  "長鑫存儲 DRAM 市占上升與 HBM3E 送樣 (CXMT gains DRAM share and samples HBM3E)", "technology",
  "chips;memory;hbm;dram;china",
  "長鑫存儲（CXMT）；中國 AI 晶片設計公司",
  "Counterpoint 估長鑫 DRAM 營收市占由 2025 年第二季 4% 升至 2026 年第二季 10%。2026 年 10 月報導長鑫向數家中國 AI 晶片業者送樣 HBM3E，良率僅 20–30%（SK 海力士約 70%）。美國 2024 年底限制 HBM 對中出口後，中國加速自製。",
  "", ["https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share",
       "https://www.trendforce.com/news/2026/10/28/news-cxmt-reportedly-ships-hbm3e-samples-eyes-production-within-2-months-despite-20-30-yields/"], "C5")

e(2024, 2029, "North America", "United States; South Korea", 40.43, -86.91,
  "SK 海力士印第安納 HBM 封裝廠與土地重劃訴訟 (SK hynix Indiana HBM packaging plant and rezoning lawsuit)", "institution",
  "chips;memory;hbm;packaging;chips act",
  "SK 海力士；美國商務部；西拉法葉市議會；普渡大學；在地居民",
  "SK 海力士 2024 年宣布在印第安納州西拉法葉投資約 38.7 億美元建 HBM 先進封裝廠，獲《晶片法》最高 4.5 億美元補助。原住宅用地 2025 年 5 月改為重工業用地，三位居民提告，2026 年 11 月和解；2026 年 8 月動土，目標 2029 年第三季量產 HBM4E。",
  "", ["https://www.trendforce.com/news/2026/11/24/news-sk-hynixs-indiana-plant-clears-nearly-two-year-rezoning-dispute-ahead-of-2029-production/",
       "https://www.trendforce.com/news/2024/08/07/news-sk-hynix-secures-up-to-usd-450-million-funding-for-indiana-packaging-facility-under-chips-act/"], "C5")

# ---------- C6 先進封裝與測試 ----------
e(2024, 2025, "East Asia", "Taiwan", 23.47, 120.30,
  "台積電 CoWoS 產能倍增仍供不應求 (TSMC doubles CoWoS capacity amid AI shortage)", "technology",
  "chips;advanced packaging;cowos;tsmc;taiwan",
  "台積電；日月光；Amkor；力成；NVIDIA",
  "CoWoS 把 GPU 與 HBM 封在同一中介層上，是 AI 加速器的瓶頸。TrendForce 報導 2025 年產能目標每月 75,000 片，約為 2024 年兩倍，含購自群創的 AP8 與台中廠區；2025 年底報導產能吃緊使美國 AI 晶片業者轉向力成至 2027 年。",
  "", ["https://www.trendforce.com/news/2025/01/02/news-tsmc-set-to-expand-cowos-capacity-to-record-75000-wafers-in-2025-doubling-2024-output/",
       "https://www.trendforce.com/news/2025/11/10/news-tsmc-cowos-capacity-crunch-reportedly-pushes-u-s-ai-chipmakers-to-powertech-through-2027/"], "C6")

e(2023, 2035, "Southeast Asia", "Vietnam; United States", 21.19, 106.06,
  "Amkor 越南北寧封測廠開幕 (Amkor opens Bac Ninh packaging plant in Vietnam)", "institution",
  "chips;packaging;osat;vietnam",
  "Amkor Technology；越南北寧省",
  "2023 年 10 月 11 日 Amkor 在北寧省安豐 2C 工業區啟用 57 英畝的廠區，規劃至 2035 年投資約 16 億美元，預期成為其最大據點，提供系統級封裝與測試。Amkor 源自 1968 年韓國 ANAM 集團，在菲律賓、馬來西亞、中國、葡萄牙設有據點。",
  "", ["https://www.trendforce.com/news/2023/10/13/news-amkors-vietnam-plant-meets-high-end-semiconductor-demand-as-advanced-packaging-thrives/",
       "https://amkor.com/company-history/"], "C6")

e(2025, 2026, "Southeast Asia", "Malaysia; Taiwan; United States", 5.30, 100.27,
  "日月光收購亞德諾檳城廠 (ASE acquires Analog Devices' Penang plant)", "other",
  "chips;packaging;osat;malaysia;penang",
  "日月光投控；亞德諾（ADI）",
  "2025 年 10 月日月光與 ADI 簽約收購其 1994 年啟用的檳城峇六拜廠，預計 2026 年上半年完成；日月光在馬來西亞的廠房面積將由約 100 萬平方英尺增至約 340 萬平方英尺。檳城是全球最大的封測聚落之一。日月光為全球最大封測廠（Gartner 估 19%，年份待查證）。",
  "S1-T168", ["https://www.trendforce.com/news/2025/10/22/news-chip-packaging-giant-ase-to-acquire-adis-penang-plant-expand-southeast-asia-footprint-by-1h26/",
              "https://www.trendforce.com/news/2023/09/06/news-ase-penang-factory-expansion-targets-revenue-doubling/",
              "https://en.wikipedia.org/wiki/ASE_Group"], "C6")

e(2024, 2027, "Southeast Asia", "Malaysia; United States", 5.36, 100.30,
  "英特爾檳城先進封裝廠暫停後重啟 (Intel's Penang advanced packaging plant paused, then readied)", "institution",
  "chips;advanced packaging;intel;malaysia;penang",
  "英特爾；檳城州政府",
  "2024 年 9 月路透報導英特爾因財務壓力暫停檳城封測擴建；2026 年 12 月英特爾宣布第一座封裝廠 PG18 已運轉、2027 年 1 月正式啟用，支援 EMIB 與 Foveros，2027–2028 年再投入約 27 億美元設備。",
  "", ["https://www.trendforce.com/news/2026/12/11/news-intel-sets-january-opening-for-penang-plant-inside-its-global-advanced-packaging-push/",
       "https://www.trendforce.com/news/2024/09/06/news-amidst-rumors-of-germany-plant-delay-intels-penang-project-also-reportedly-on-hold/"], "C6")

from collections import Counter
c = Counter(r["_sub"] for r in R)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=H)
    w.writeheader()
    for i, r in enumerate(R, 1):
        r = dict(r); r.pop("_sub")
        r["id"] = f"G1-{i:03d}"
        w.writerow(r)
print(len(R), sorted(c.items()))
print("pending", sum("待查證" in r["outcome"] for r in R))
