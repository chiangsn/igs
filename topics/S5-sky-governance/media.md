# 多媒體資源

> 網址都在 2026-12-17 用 HTTP 請求確認過，除非另外註明，回應都是 200。說明文字依各頁面的標題與摘要撰寫，影片和 Podcast 的內容尚未逐一看過或聽過，課堂使用前請先預覽。

## 一、影片、紀錄片與視覺調查

| 資源 | 製作者 | 內容與用法 | 對應事件 |
|---|---|---|---|
| [Drone Strikes（系列調查）](https://forensic-architecture.org/case/drone-strikes) | Forensic Architecture | 五個無人機攻擊案例的建築與影像鑑識，其中 Datta Khel 案曾由聯合國特別報告員 Emmerson 在 2013 年的報告中提出。適合討論「從地面重建從空中發生的事」 | T109、S2-T047 |
| [Drone Strike in Miranshah](https://forensic-architecture.org/investigation/drone-strike-in-miranshah) | Forensic Architecture | 用一段從北瓦濟里斯坦流出的影片，逐格分析並以 3D 模型和衛星影像比對，重建 2012 年的一次攻擊 | T107、S2-T047 |
| [Plan C for Civilization（紀錄片介紹）](https://www.eenews.net/articles/documentary-explores-sci-fi-world-of-geoengineering/) | E&E News 報導 Ben Kalina 的紀錄片 | 紀錄片追蹤十多年來的太陽地球工程研究，包括 Make Sunsets。頁面是報導，不是影片本身 | T181、T164 |
| [Space Debris（ESA 專區）](https://www.esa.int/Space_Safety/Space_Debris) | 歐洲太空總署 | 太空碎片的影片、圖解與年度報告，可以搭配 `data/debris-events.csv` 使用 | T086、T087、T094 |

## 二、Podcast

| 資源 | 製作者 | 內容 | 對應事件 |
|---|---|---|---|
| [Lawfare Daily: Chris Johnson on Space Law (or Lack Thereof)](https://www.lawfaremedia.org/article/lawfare-daily--chris-johnson-on-space-law-(or-lack-thereof)) | Lawfare | 太空法的現況，說明阿提米絲協定不是有拘束力的國際法，而是政策文件 | T030、T146 |
| [The Laws of Space Mining](https://www.law.uw.edu/news-events/discovery/season-6/the-laws-of-space-mining) | 華盛頓大學法學院 Discovery 節目 | 來賓是 Blue Origin 的法律顧問，談月球與天體資源利用的法律問題。這是業界觀點，使用時要搭配批判性的讀物 | T113、T159 |
| [Space Policy Edition（節目首頁）](https://www.planetary.org/planetary-radio/space-policy-edition) | The Planetary Society | 每月一集的太空政策節目，可以從檔案中挑選單集 | — |
| [Space Policy Edition: Grey Zones of Space Governance](https://planetary.org/planetary-radio/grey-zones-in-space-governance) | The Planetary Society | Laura Delgado López 討論 Jessica West 的論文〈Clearing the Fog: The Grey Zones of Space Governance〉 | T136、T147 |
| [Space Policy Edition: How Russia's Invasion of Ukraine Reaches Space](https://www.planetary.org/planetary-radio/mariel-borowitz-ukraine-invasion-space) | The Planetary Society | Mariel Borowitz 談俄烏戰爭對國際太空合作、商業衛星和碎片管理的影響 | T162、T197、S2-T111 |
| [1A: Space（2025-06-04）](https://www.npr.org/2025/06/04/1253616105/1a-space-06-04-2025) | NPR 1A 與 Click Here | 太空碎片，以及舊衛星被駭客利用的風險。HTTP 檢查回 403（擋自動請求），網址出自搜尋結果 | T094、T129 |

## 三、互動資料、資料庫與地圖

| 資源 | 製作者 | 內容與用法 |
|---|---|---|
| [CelesTrak SATCAT 搜尋](https://celestrak.org/satcat/search.php) | CelesTrak | 所有已編目的太空物體，可以查任一國家或任一顆衛星。本主題的 `data/` 統計就是從這裡產生的 |
| [UNOOSA 太空物體登記索引](https://www.unoosa.org/oosa/osoindex/index.jspx) | 聯合國外太空事務廳 | 依登記公約向聯合國登記的物體，可以和 CelesTrak 比對，看出哪些物體沒有登記 |
| [UNOOSA 太空法專區](https://www.unoosa.org/oosa/en/ourwork/spacelaw/index.html) | 聯合國外太空事務廳 | 五個條約、各項原則與準則的原文 |
| [UCS Satellite Database](https://www.ucs.org/resources/satellite-database) | 憂思科學家聯盟 | 運作中衛星的用途、擁有者與軌道（Excel 下載；已暫停更新） |
| [GCAT](https://planet4589.org/space/gcat/index.html) | Jonathan McDowell | 天文學家維護的發射與太空物體總目錄 |
| [ESA Space Environment Report 2025](https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2025) | 歐洲太空總署 | 軌道擁擠程度與碎片的年度統計（S5-031） |
| [Global Counterspace Capabilities](https://swfound.org/counterspace/) | Secure World Foundation | 各國反衛星能力的年度報告（S5-041） |
| [CSIS Aerospace Security](https://aerospace.csis.org/) | 戰略暨國際研究中心 | 太空威脅評估與反衛星試射的圖表 |
| [Artemis Accords](https://www.nasa.gov/artemis-accords/) | NASA | 協定原文與簽署國清單，可以和 ILRS 夥伴對照畫出「月球陣營」地圖 |
| [Copernicus Data Space](https://dataspace.copernicus.eu/) | 歐盟 | Sentinel 衛星影像，免費開放（T106） |
| [Starlink 即時地圖介紹](https://www.universetoday.com/articles/watch-a-real-time-map-of-starlinks-orbiting-earth) | Universe Today | 介紹一個個人製作的 Starlink 即時地圖，可以讓學生看見星系的密度 |
| [Airwars](https://airwars.org/) | Airwars | 空襲與無人機攻擊的平民傷亡紀錄，逐事件記載 |
| [The Drone War in Pakistan](https://www.newamerica.org/future-security/reports/americas-counterterrorism-wars/the-drone-war-in-pakistan/) | New America | 美國在巴基斯坦無人機攻擊的統計 |
| [Drone War（專案封存）](https://www.thebureauinvestigates.com/projects/drone-war) | Bureau of Investigative Journalism | 巴基斯坦、葉門、索馬利亞、阿富汗的無人機攻擊資料（已停止更新） |
| [Drone Wars UK](https://dronewars.net/) | Drone Wars UK | 英國無人機政策與出口的追蹤 |
| [Geoengineering Map](https://map.geoengineeringmonitor.org/) | ETC Group、Heinrich Böll 基金會 | 全球地球工程與天氣改造計畫的互動地圖。製作者是反對地球工程的倡議團體，只當線索使用 |

## 四、中文資源

| 資源 | 製作者 | 內容 | 對應事件 |
|---|---|---|---|
| [中国地球工程计划被指"黄粱美梦"](https://dialogue.earth/zh/3/41834/) | 對話地球 | 中國加大人工增雨力度，以及專家的質疑 | T153 |
| [星鏈是台灣2027保命符，無論馬斯克是否親中都得開放](https://www.thenewslens.com/article/268005) | 關鍵評論網 | 評論文章：台灣引進低軌衛星服務的持股限制與國安考量 | T176 |
| [中華電信發射首顆主權衛星（封面故事）](https://www.mirrormedia.mg/story/20261027fin005) | 鏡週刊 | 中華電信的主權衛星與低軌衛星聯盟構想 | T176 |
| [國家太空中心](https://www.tasa.org.tw/) | 國家太空中心 | 台灣的太空計畫與《太空發展法》相關資訊 | T160 |
| [遙控無人機管理資訊系統](https://drone.caa.gov.tw/) | 交通部民用航空局 | 台灣無人機註冊、操作證與禁限航區 | T152 |

## 五、第二輪補充（2026-12-17）

> 網址都在 2026-12-17 實際開啟，標題與日期依頁面中繼資料核對，另有註明的除外。影片和 Podcast 的內容沒有逐一看過或聽過，課堂使用前請先預覽。

### 全球南方製作或發聲的影片與報導

- **Wounds of Waziristan**
  - 製作者：Madiha Tahir（巴基斯坦裔記者）；2013 年 11 月 4 日由 Democracy Now! 獨家播出
  - 網址：https://www.democracynow.org/2013/11/4/wounds_of_waziristan_exclusive_broadcast_of
  - 說明：約 25 分鐘的紀錄片，到巴基斯坦西北部記錄無人機攻擊倖存者與受害家屬的日常恐懼，受訪者包括後來失蹤的反無人機運動者 Karim Khan。巴基斯坦《The News》曾刊評論質疑本片對塔利班的處理（https://thenews.com.pk/tns/detail/554194-timid-treatment），可一併給學生看。
  - 對應事件：S5-T107；S2-T047

- **Farea al-Muslimi 在美國參議院的證詞影片**
  - 製作者：The Bureau of Investigative Journalism 整理影片（2013-04-24）；證詞者為葉門記者 Farea al-Muslimi
  - 網址：https://www.thebureauinvestigates.com/stories/2013-04-24/watch-yemeni-tells-us-senate-drones-are-fuelling-anti-americanism
  - 說明：2013 年 4 月 23 日參議院司法委員會首次公開舉行的無人機聽證，al-Muslimi 講述家鄉 Wessab 村五天前遭無人機攻擊的經過。Democracy Now! 隔天的專訪：https://www.democracynow.org/2013/4/25/yemeni_activist_farea_al_muslimi_urges
  - 對應事件：S5-T108、S5-T109

- **"Drone Strikes are the Face of America in Yemen"**
  - 製作者：Global Voices，作者 Noon Arabia（葉門部落客），2013-04-25
  - 網址：https://globalvoices.org/2013/04/25/witness-drone-strikes-are-the-face-of-america-in-yemen/
  - 說明：由葉門作者整理 al-Muslimi 證詞與葉門社群媒體的反應，是阿拉伯世界觀點的短文，可搭配上一項影片。
  - 對應事件：S5-T108、S5-T109

- **Ampliação de base espacial da ditadura ameaça repetir despejo de quilombolas**（葡萄牙文報導）
  - 製作者：Ana Mendes，National Geographic Brasil（與 Pulitzer Center 合作），2021-07-16
  - 網址：https://www.nationalgeographicbrasil.com/historia/2021/07/ampliacao-de-base-espacial-da-ditadura-ameaca-repetir-despejo-de-quilombolas
  - 說明：巴西阿爾坎塔拉發射場 1980 年代建在全國最大的基隆波拉（quilombola）領土上，強制遷移 312 戶；報導波索納洛政府擴建計畫可能再度迫遷。Pulitzer Center 有英文摘譯：https://pulitzercenter.org/pt-br/stories/ampliacao-de-base-espacial-da-ditadura-ameaca-repetir-despejo-de-quilombolas
  - 對應事件：S5-T233；相關讀物 S5-150、S5-160、S5-161

- **African Space Agency Now Operational**
  - 製作者：Space in Africa（非洲在地的太空產業媒體），作者 Mustapha Iderawumi，2025-04-20
  - 網址：https://spaceinafrica.com/2025/04/20/african-space-agency-now-operational/
  - 說明：非洲媒體報導非洲太空署在開羅太空城正式啟用，是非洲觀點的太空政策新聞來源，網站另有非洲各國太空計畫的持續報導。
  - 對應事件：S5-T204

### 歷史事件的檔案影音與紀錄

- **Soviet nuclear satellite crashes in Northwest Territories in 1978**（CBC 檔案影片）
  - 製作者：CBC Archives，原播出於 1978-02-02 CBC 節目 *What's New?*
  - 網址：https://www.cbc.ca/archives/soviet-nuclear-satellite-crashes-in-northwest-territories-1.3943373
  - 說明：約 3 分鐘的當年電視片段，六名北方探險隊員找到 1978 年 1 月 24 日墜落的宇宙 954 號衛星殘骸。
  - 對應事件：S5-T050

- **Operation Morning Light**（Podcast，CBC 介紹文章）
  - 製作者：Michael LaPointe 與 Dëneze Nakehk'o（Dene 族廣播人），CBC，2022-11-14 介紹文
  - 網址：https://www.cbc.ca/news/canada/north/cosmos-954-1.6650994
  - 說明：從 Dene 族傳統領域的角度重述宇宙 954 號墜落與後續清理，談事件對原住民社群的長期影響；可補足以國家求償為主的敘事。
  - 對應事件：S5-T050

- **The Week at the United Nations**（1983 年廣播，KAL 007）
  - 製作者：LBC/IRN（英國廣播檔案，Learning on Screen 典藏），1983 年，10 分 38 秒
  - 網址：https://learningonscreen.ac.uk/lbc/search/index.php/segment/0014100246021
  - 說明：當年安理會討論大韓航空 007 號班機遭擊落的廣播剪輯，收錄美國大使 Kirkpatrick、蘇聯代表 Troyanovsky，以及日本、加拿大、中國、賴比瑞亞、奈及利亞、孟加拉、波蘭、南韓代表的發言。**收聽需登入**（英國 Learning on Screen 會員機構帳號），目錄頁可公開瀏覽。
  - 對應事件：S5-T057

- **Security Council Official Records, 2471st meeting, 6 September 1983（S/PV.2471）**
  - 製作者：聯合國安理會
  - 網址：https://digitallibrary.un.org/record/47999/files/S_PV.2471-EN.pdf（PDF，16 頁，curl 下載確認）
  - 說明：Kirkpatrick 在會上播放蘇聯攔截機通話錄音的會議紀錄，可搭配上一項廣播使用，讓學生比較各國對領空主權與民航安全的論述。這是文字檔案，不是影音。
  - 對應事件：S5-T057

- **Commission MacBride sur les problèmes de communication**（UNESCO 檔案影片）
  - 製作者：UNESCO Multimedia Archives（INA–UNESCO 典藏）
  - 網址：https://www.unesco.org/archives/multimedia/document-3975
  - 說明：MacBride 委員會會議的無聲原始片段（rushes）。UNESCO 網站對自動請求顯示驗證碼，這筆是用網路封存（http://web.archive.org/web/20261121220205/https://www.unesco.org/archives/multimedia/document-3975 ）確認標題與「無聲」說明；同一檔案庫另有 1980 年報告呈交 M'Bow 與貝爾格勒大會的無聲片段（document-3119，未能確認內容）。
  - 對應事件：S5-T053

- **波哥大宣言**：沒有找到可確認的紀錄片、檔案影片或 Podcast。

### 中文 Podcast

- **【Podcast】火箭阿伯吳宗信的衛星關鍵字：驚動國家級警報的低軌道衛星是什麼？獵風者號掌握海面風速的關鍵？如何避免太空垃圾撞擊？**
  - 製作者：少年報導者 The Reporter for Kids；來賓：國家太空中心主任吳宗信
  - 網址：https://kids.twreporter.org/article/podcast-news-keyword-satellite
  - 說明：從中國衛星發射觸發台灣國家級警報談起，解釋低軌衛星、立方衛星，以及衛星如何閃避太空垃圾，適合大一入門。頁面沒有顯示日期，依內容推估為 2024 年 1 月前後（待確認）。
  - 對應事件：S5-T086、S5-T160

- **【Podcast】從8成本土自製率的福衛八號，看台灣如何走出自己的太空路？更將與美國展開新的「太空援助法」？**
  - 製作者：報導者 The Reporter，2026-04-15（台灣時間）
  - 網址：https://www.twreporter.org/a/podcast-2026-04-15
  - 說明：談福衛八號首顆衛星傳回影像、本土自製率，以及台美太空合作的新進展；可搭配報導者的福衛八號國安報導（S5-174）。
  - 對應事件：S5-T160

- **科技島讀Podcast｜太空的遊戲場：星鏈打造衛星網絡**
  - 製作者：天下雜誌（科技島讀），2021-03-25，約 37 分鐘
  - 網址：https://www.cw.com.tw/article/5144552
  - 說明：介紹 SpaceX 星鏈的低軌衛星網路與商業模式，可作為討論大型星系、軌道與頻譜分配的背景。
  - 對應事件：S5-T176、S5-T137

- **人造卫星商业化 太空垃圾成灾**
  - 製作者：SBS 中文（澳洲公共廣播的華語節目），2020-10-07
  - 網址：https://www.sbs.com.au/language/chinese/zh-hans/podcast-episode/the-problem-of-too-many-satellites-orbiting-around-the-world/kc73mivim
  - 說明：普通話節目，談衛星商業化之後太空垃圾氾濫的問題，入門程度。
  - 對應事件：S5-T086、S5-T094

## 六、尚缺

- **影片**：沒有找到以薩米人或南方國家為主角的氣候工程影片；波哥大宣言、NWICO 的紀錄片仍未找到（NWICO 只有 UNESCO 的 MacBride 委員會檔案片段）。
- **全球南方製作的資源**：第二輪補了巴基斯坦、葉門、巴西、非洲的材料；東南亞、拉美西語區的影音仍缺。
