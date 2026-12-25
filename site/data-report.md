# 資料品質報告

> 由 `site/scripts/build-data.mjs` 於 build 時自動產生（2026-12-25 15:18 UTC）。請勿手動編輯；資料問題請轉告對應的主題 session 修正 `topics/` 下的檔案。

## 總覽

| 主題 | 事件 | 讀物 | 概念 | 一手文件 | 跨國連結 | Markdown 文件 | 待查證（事件／讀物／概念／一手文件／跨國連結） | 警告 |
|---|---|---|---|---|---|---|---|---|
| S1 History of Global Environmental Justice | 312 | 122 | 36 | 0 | 70 | 20 | 17／0／1／0／6 | 0 |
| S2 戰爭與其延伸影響 | 250 | 174 | 34 | 0 | 88 | 20 | 0／0／0／0／9 | 0 |
| S3 科技全球發展史 | 238 | 295 | 41 | 0 | 64 | 18 | 0／0／0／0／14 | 0 |
| S4 永續發展的全球治理史 | 248 | 148 | 40 | 55 | 90 | 21 | 0／0／0／0／15 | 0 |
| S5 跨國天空的科技治理（無人機、衛星等） | 256 | 175 | 32 | 0 | 90 | 18 | 5／0／0／0／27 | 1 |
| S6 GenAI 產業鏈：從原物料（例如稀土）到消費端與廢棄物處理 | 306 | 80 | 32 | 0 | 42 | 19 | 22／0／1／0／4 | 6 |

## S1：History of Global Environmental Justice

資料夾：`topics/S1-global-env-justice`

### 警告（0）

沒有發現格式問題。

### 說明

- concepts.csv 有 9 筆 `origin_region` 不是單一固定分類（含多區域或括號補充），網站以字串中出現的固定分類歸類。CLAUDE.md 未規範此欄，僅供參考。
- 推導的事件內負擔轉嫁（待確認）：48 筆事件、53 條線（有方向 42、無方向 11）。三國以上、看不出方向而不收：S1-T086（Bangladesh、India、Pakistan）。
- 歷史分期：名稱取自 `overview.md` 的「第 N 期」標題，年份邊界取自 `data/README.md` 的分期分布（6 期）。
- linked_ids 有 228 條只單向記錄；網絡圖一律合併為無向邊。
- 南北分類（G77 成員）無法判斷的國家或地區：French Polynesia、Taiwan、Western Sahara、Soviet Union、Hong Kong；含這些國家的事件歸「無法判斷」。
- 南北分類（世界銀行所得分組）無法判斷的國家或地區：Western Sahara、Soviet Union；含這些國家的事件歸「無法判斷」。
- 南北分類：連結兩端涉及 67 個國家或地區，其中 13 個在不同分類下歸屬不同；兩種分類對連結的判斷有 12 條不一致。
- links.csv：70 列，網站使用 70 條。主要 flow：material 24、ideas 24、people 12、media 5、capital 4、technology 1。mechanism：scale_up 18、boomerang 8、memory 7、geopolitical 5、litigation 5、template 4、evasion 4、colonial 4、burden_shifting 3、commodity_chain 3、diffusion 3、translation 3、contestation 2、imposition 1。次要機制（mechanism_2）：commodity_chain 7、burden_shifting 5、colonial 4、litigation 4、diffusion 4、geopolitical 3、translation 2、memory 1、scale_up 1。跨主題 7 條。

### 待查證項目

- 事件 `S1-T015` Esquel 反氰化物金礦公投
- 事件 `S1-T034` 「鋰三角」能源轉型礦產衝突
- 事件 `S1-T055` Xolobeni Amadiba 反鈦礦運動
- 事件 `S1-T062` Bergama 反氰化物金礦運動
- 事件 `S1-T067` Imider 反銀礦取水靜坐
- 事件 `S1-T126` 源進人造絲二硫化碳職業病事件
- 事件 `S1-T147` 桃園觀音高銀化工「鎘米」事件
- 事件 `S1-T148` 新竹水源里反李長榮化工圍廠
- 事件 `S1-T149` 鹿港反杜邦運動
- 事件 `S1-T155` 原住民族「還我土地」運動
- 事件 `S1-T160` 七股反濱南工業區（黑面琵鷺）
- 事件 `S1-T161` 台中反拜耳運動
- 事件 `S1-T168` 日月光 K7 廠排放廢水事件
- 事件 `S1-T170` 亞泥太魯閣礦權展延爭議與礦業法修法
- 事件 `S1-T238` 「癌症巷」反台塑 Sunshine Project 運動
- 事件 `S1-T299` Cabinda 海岸漏油與漁民
- 事件 `S1-T303` Rogun 水壩與中亞上下游水權爭端
- 概念 公害（kōgai）
- 跨國連結 `S1-L011`（S1-T118 → S1-T096）
- 跨國連結 `S1-L045`（S1-T158 → S1-T133）
- 跨國連結 `S1-L047`（S1-T252 → S1-T021）
- 跨國連結 `S1-L053`（S1-T123 → S1-T146）
- 跨國連結 `S1-L055`（S1-T042 → S1-T056）
- 跨國連結 `S1-L074`（S1-T092 → S1-T270）

## S2：戰爭與其延伸影響

資料夾：`topics/S2-war`

### 警告（0）

沒有發現格式問題。

### 說明

- concepts.csv 有 2 筆 `origin_region` 不是單一固定分類（含多區域或括號補充），網站以字串中出現的固定分類歸類。CLAUDE.md 未規範此欄，僅供參考。
- 歷史分期：名稱取自 `overview.md` 的「第 N 期」標題，年份邊界取自 `data/README.md` 的分期分布（6 期）。
- linked_ids 有 38 條只單向記錄；網絡圖一律合併為無向邊。
- 南北分類（G77 成員）無法判斷的國家或地區：Taiwan、Soviet Union、Austria-Hungary、Ottoman Empire、Kosovo、Hong Kong；含這些國家的事件歸「無法判斷」。
- 南北分類（世界銀行所得分組）無法判斷的國家或地區：Soviet Union、Austria-Hungary、Ottoman Empire；含這些國家的事件歸「無法判斷」。
- 南北分類：連結兩端涉及 96 個國家或地區，其中 16 個在不同分類下歸屬不同；兩種分類對連結的判斷有 21 條不一致。
- links.csv：88 列，網站使用 88 條。主要 flow：ideas 48、people 21、material 8、technology 8、media 3。mechanism：geopolitical 30、scale_up 20、litigation 11、evasion 6、colonial 5、template 5、diffusion 3、memory 2、imposition 2、contestation 2、commodity_chain 1、burden_shifting 1。次要機制（mechanism_2）：memory 6、diffusion 3、evasion 3、boomerang 2、template 2、geopolitical 1、commodity_chain 1、litigation 1、burden_shifting 1、colonial 1、contestation 1。跨主題 13 條。

### 待查證項目

- 跨國連結 `S2-L002`（S1-T063 → S2-T247）
- 跨國連結 `S2-L003`（S1-T092 → S2-T206）
- 跨國連結 `S2-L007`（S1-T201 → S2-T165）
- 跨國連結 `S2-L023`（S2-T055 → S2-T057）
- 跨國連結 `S2-L027`（S2-T073 → S2-T074）
- 跨國連結 `S2-L039`（S2-T075 → S2-T160）
- 跨國連結 `S2-L051`（S2-T040 → S2-T153）
- 跨國連結 `S2-L079`（S2-T002 → S2-T154）
- 跨國連結 `S2-L081`（S2-T063 → S2-T092）

## S3：科技全球發展史

資料夾：`topics/S3-technology-history`

### 警告（0）

沒有發現格式問題。

### 說明

- 概念依 topic-config.json 的 conceptGroups 分組：技術移轉與現代化 7 個、適當技術 7 個、科技政治與當代 27 個。
- concepts.csv 有 15 筆 `origin_region` 不是單一固定分類（含多區域或括號補充），網站以字串中出現的固定分類歸類。CLAUDE.md 未規範此欄，僅供參考。
- 歷史分期：名稱取自 `overview.md` 的「第 N 期」標題，年份邊界取自 `data/README.md` 的分期分布（6 期）。
- issue 欄位有 10 個關鍵字不在 topic-config.json 的 issueGroups 中，論點視圖不計入：finance（23）、trade（51）、labor（16）、energy（30）、environment（15）、mining（4）、conflict（1）、diplomacy（1）、climate（3）、industrialization（1）。
- 讀物標籤篩選「三個概念」：3 個值，103 / 295 筆讀物至少有一個（technology transfer 52、appropriate technology 26、technopolitics 56）。
- 讀物標籤篩選「時期」：5 個值，82 / 295 筆讀物至少有一個（classic 23、1970s-80s 19、1990s 6、2000s 3、contemporary 40）。
- linked_ids 有 130 條只單向記錄；網絡圖一律合併為無向邊。
- 南北分類（G77 成員）無法判斷的國家或地區：Western Sahara、Taiwan、Soviet Union、Greenland；含這些國家的事件歸「無法判斷」。
- 南北分類（世界銀行所得分組）無法判斷的國家或地區：Western Sahara、Soviet Union；含這些國家的事件歸「無法判斷」。
- 南北分類：連結兩端涉及 57 個國家或地區，其中 7 個在不同分類下歸屬不同；兩種分類對連結的判斷有 10 條不一致。
- links.csv：64 列，網站使用 64 條。主要 flow：ideas 22、technology 19、people 9、capital 9、material 5。mechanism：geopolitical 17、diffusion 11、template 8、commodity_chain 6、colonial 5、scale_up 5、imposition 5、translation 4、contestation 2、boomerang 1。次要機制（mechanism_2）：commodity_chain 5、colonial 3、geopolitical 2、litigation 1、scale_up 1、boomerang 1。跨主題 7 條。

### 待查證項目

- 跨國連結 `S3-L003`（S3-T009 → S3-T027）
- 跨國連結 `S3-L006`（S3-T017 → S3-T024）
- 跨國連結 `S3-L009`（S3-T025 → S3-T032）
- 跨國連結 `S3-L024`（S3-T056 → S3-T070）
- 跨國連結 `S3-L033`（S3-T072 → S3-T094）
- 跨國連結 `S3-L034`（S3-T074 → S3-T109）
- 跨國連結 `S3-L036`（S3-T093 → S3-T101）
- 跨國連結 `S3-L038`（S4-T099 → S3-T224）
- 跨國連結 `S3-L042`（S3-T169 → S3-T113）
- 跨國連結 `S3-L046`（S1-T250 → S3-T130）
- 跨國連結 `S3-L051`（S3-T127 → S3-T128）
- 跨國連結 `S3-L059`（S3-T144 → S3-T159）
- 跨國連結 `S3-L060`（S3-T151 → S3-T155）
- 跨國連結 `S3-L063`（S3-T157 → S3-T209）

## S4：永續發展的全球治理史

資料夾：`topics/S4-sustainable-development-governance`

### 警告（0）

沒有發現格式問題。

### 說明

- concepts.csv 有 26 筆 `origin_region` 不是單一固定分類（含多區域或括號補充），網站以字串中出現的固定分類歸類。CLAUDE.md 未規範此欄，僅供參考。
- documents.csv 的 `doc_type` 實際值（CLAUDE.md 未規範，網站照原值顯示）：declaration 12、report 12、programme 7、resolution 7、goal-framework 5、other 5、treaty 4、model 2、speech 1。
- documents.csv 的 `module` 實際值（一份文件可屬多個單元，共 77 次）：M06 12、M09 8、M13 8、M14 7、M03 6、M07 6、M04 5、M10 5、M05 4、M12 4、M01 3、M02 3、M08 3、M11 3；沒有標單元的文件 0 份。
- 歷史分期：名稱取自 `overview.md` 的「第 N 期」標題，年份邊界取自 `data/README.md` 的分期分布（7 期）。
- 讀物標籤篩選「專題單元」：14 個值，148 / 148 筆讀物至少有一個（M01 12、M02 14、M03 26、M04 17、M05 16、M06 22、M07 10、M08 8、M09 13、M10 12、M11 10、M12 17、M13 23、M14 20）。
- 讀物標籤篩選「學術傳統」：6 個值，55 / 148 筆讀物至少有一個（hist:devstudies 13、hist:envhist 8、hist:govstudies 9、hist:indicators 9、hist:population 9、hist:postdev 7）。
- 南北分類（G77 成員）無法判斷的國家或地區：Taiwan、Soviet Union、Cook Islands；含這些國家的事件歸「無法判斷」。
- 南北分類（世界銀行所得分組）無法判斷的國家或地區：Soviet Union、Cook Islands；含這些國家的事件歸「無法判斷」。
- 南北分類：連結兩端涉及 55 個國家或地區，其中 9 個在不同分類下歸屬不同；兩種分類對連結的判斷有 16 條不一致。
- links.csv：90 列，網站使用 90 條。主要 flow：ideas 69、capital 8、technology 7、people 3、material 3。mechanism：scale_up 29、template 14、translation 13、diffusion 10、contestation 8、evasion 7、geopolitical 4、imposition 4、boomerang 1。次要機制（mechanism_2）：translation 6、template 3、geopolitical 3、contestation 3、imposition 2、burden_shifting 2、commodity_chain 1。跨主題 17 條。

### 待查證項目

- 跨國連結 `S4-L005`（S4-T009 → S3-T058）
- 跨國連結 `S4-L011`（S4-T019 → S4-T237）
- 跨國連結 `S4-L024`（S4-T060 → S1-T130）
- 跨國連結 `S4-L026`（S4-T068 → S4-T067）
- 跨國連結 `S4-L039`（S4-T083 → S4-T124）
- 跨國連結 `S4-L040`（S4-T096 → S4-T124）
- 跨國連結 `S4-L049`（S4-T105 → S4-T152）
- 跨國連結 `S4-L055`（S4-T113 → S4-T119）
- 跨國連結 `S4-L065`（S4-T138 → S1-T253）
- 跨國連結 `S4-L068`（S4-T152 → S4-T158）
- 跨國連結 `S4-L074`（S4-T158 → S4-T172）
- 跨國連結 `S4-L075`（S4-T233 → S4-T173）
- 跨國連結 `S4-L077`（S4-T159 → S4-T188）
- 跨國連結 `S4-L079`（S4-T170 → S4-T173）
- 跨國連結 `S4-L080`（S4-T215 → S4-T173）

## S5：跨國天空的科技治理（無人機、衛星等）

資料夾：`topics/S5-sky-governance`

### 警告（1）

| 位置 | 問題 |
|---|---|
| timeline.csv 第 89 列（S5-T088） | 座標無效或缺漏（lat=, lon=），地圖不顯示此事件 |

### 說明

- concepts.csv 有 14 筆 `origin_region` 不是單一固定分類（含多區域或括號補充），網站以字串中出現的固定分類歸類。CLAUDE.md 未規範此欄，僅供參考。
- 歷史分期：名稱取自 `overview.md` 的「第 N 期」標題，年份邊界取自 `data/README.md` 的分期分布（6 期）。
- issue 欄位有 28 個關鍵字不在 topic-config.json 的 issueGroups 中，論點視圖不計入：spectrum（18）、standards（28）、sovereignty（110）、airspace（56）、civil aviation（39）、commercialization（39）、weather modification（18）、reconnaissance（9）、arms control（35）、Global South（53）、balloons（7）、satellites（32）、space law（52）、debris（32）、orbit allocation（14）、broadcasting（12）、solar geoengineering（20）、lunar（14）、ASAT（13）、remote sensing（18）、navigation（7）、human rights（28）、missiles（12）、export control（18）、drones（36）、targeted killing（9）、constellations（13）、indigenous（3）。
- linked_ids 有 163 條只單向記錄；網絡圖一律合併為無向邊。
- 南北分類（G77 成員）無法判斷的國家或地區：Soviet Union；含這些國家的事件歸「無法判斷」。
- 南北分類（世界銀行所得分組）無法判斷的國家或地區：Soviet Union；含這些國家的事件歸「無法判斷」。
- 南北分類：連結兩端涉及 61 個國家或地區，其中 9 個在不同分類下歸屬不同；兩種分類對連結的判斷有 16 條不一致。
- links.csv：90 列，網站使用 90 條。主要 flow：ideas 53、technology 24、media 6、material 4、people 2、capital 1。mechanism：scale_up 23、geopolitical 22、template 14、evasion 8、contestation 7、litigation 5、diffusion 5、imposition 2、commodity_chain 2、colonial 1、memory 1。次要機制（mechanism_2）：template 5、geopolitical 3、litigation 2、translation 1、evasion 1、diffusion 1。跨主題 16 條。

### 待查證項目

- 事件 `S5-T015` 泰國皇家人工降雨計畫 (Royal Rainmaking Project, Fon Luang)
- 事件 `S5-T054` UNEP 國家間天氣改造合作條款 (UNEP Provisions for co-operation between States in weather modification)
- 事件 `S5-T214` 伍麥拉火箭試射場與英澳聯合計畫 (Woomera rocket range and the Anglo-Australian Joint Project)
- 事件 `S5-T221` 湯加指控印尼干擾其衛星：東經 134 度軌道位置衝突 (Tonga–Indonesia orbital slot and jamming dispute)
- 事件 `S5-T234` 海南島 EP-3 撞機事件與專屬經濟區上空偵察爭議 (2001 Hainan Island EP-3 incident)
- 跨國連結 `S5-L002`（S5-T007 → S5-T250）
- 跨國連結 `S5-L008`（S5-T027 → S5-T046）
- 跨國連結 `S5-L015`（S5-T039 → S5-T062）
- 跨國連結 `S5-L017`（S5-T041 → S5-T047）
- 跨國連結 `S5-L018`（S3-T099 → S5-T048）
- 跨國連結 `S5-L020`（S5-T046 → S5-T061）
- 跨國連結 `S5-L031`（S5-T063 → S5-T254）
- 跨國連結 `S5-L032`（S5-T065 → S5-T221）
- 跨國連結 `S5-L035`（S3-T174 → S5-T148）
- 跨國連結 `S5-L036`（S5-T218 → S5-T226）
- 跨國連結 `S5-L038`（S5-T070 → S5-T087）
- 跨國連結 `S5-L039`（S5-T078 → S5-T236）
- 跨國連結 `S5-L041`（S5-T079 → S2-T047）
- 跨國連結 `S5-L043`（S2-T047 → S5-T108）
- 跨國連結 `S5-L047`（S5-T082 → S5-T243）
- 跨國連結 `S5-L048`（S5-T085 → S5-T101）
- 跨國連結 `S5-L049`（S5-T085 → S5-T132）
- 跨國連結 `S5-L054`（S5-T095 → S5-T243）
- 跨國連結 `S5-L056`（S5-T098 → S5-T243）
- 跨國連結 `S5-L057`（S5-T238 → S5-T157）
- 跨國連結 `S5-L065`（S5-T116 → S5-T190）
- 跨國連結 `S5-L066`（S5-T123 → S5-T134）
- 跨國連結 `S5-L068`（S5-T135 → S5-T171）
- 跨國連結 `S5-L073`（S5-T155 → S5-T167）
- 跨國連結 `S5-L081`（S5-T175 → S5-T189）
- 跨國連結 `S5-L089`（S5-T209 → S5-T211）
- 跨國連結 `S5-L090`（S5-T210 → S5-T211）

## S6：GenAI 產業鏈：從原物料（例如稀土）到消費端與廢棄物處理

資料夾：`topics/S6-genai-supply-chain`

### 警告（6）

| 位置 | 問題 |
|---|---|
| data/concepts.csv 第 11 列 | 必填欄位空白：year |
| data/concepts.csv 第 12 列 | 必填欄位空白：year |
| data/concepts.csv 第 18 列 | 必填欄位空白：year |
| data/concepts.csv 第 22 列 | 必填欄位空白：year |
| data/concepts.csv 第 25 列 | 必填欄位空白：year |
| data/concepts.csv 第 33 列 | 必填欄位空白：year |

### 說明

- 概念依 `layer` 欄分組：A 礦產與上游材料 3、B 半導體設備 0、C 晶片設計與製造 1、D 伺服器、網路與物流 2、E 資料中心 1、F 能源與水 2、G 資本 1、H 訓練資料 6、I 勞動與人才 3、J 模型、雲端與應用 4、K 消費與社會 2、L 汰換、回收與廢棄 2、M 跨段治理 5。
- concepts.csv 有 6 筆 `origin_region` 不是單一固定分類（含多區域或括號補充），網站以字串中出現的固定分類歸類。CLAUDE.md 未規範此欄，僅供參考。
- issue 欄位有 565 個關鍵字不在 topic-config.json 的 issueGroups 中，論點視圖不計入：rare earths（19）、mining（6）、united states（8）、history（4）、pollution（2）、china（35）、tin（1）、corruption（1）、indonesia（1）、conflict（1）、myanmar（1）、polysilicon（1）、forced labor（1）、xinjiang（1）、uflpa（1）、neon（1）、war（4）、lithography（6）、ukraine（2）、copper（2）、protest（3）、panama（1）、photoresist（2）、industrial policy（5）、japan（12）、quartz（1）、disaster（1）、north carolina（1）、supply chain（5）、magnets（3）、refining（3）、malaysia（8）、australia（6）、silicon wafers（1）、chips act（3）、taiwan（5）、helium（1）、qatar（2）、semiconductors（8）、abf（1）、substrates（1）、ai chips（5）、euv（2）、light source（1）、merger（2）、optics（1）、germany（2）、entity list（3）、high-na euv（1）、intel（4）、investment（5）、semi（1）、etching（1）、deposition（1）、localization（1）、components（2）、netherlands（2）、southeast asia（3）、subsystems（1）、penang（3）、cuda（1）、software（2）、gpu computing（1）、risc-v（1）、open source（2）、switzerland（1）、export controls（24）、arm（1）、ip（1）、antitrust（2）、foundry（6）、smic（1）、huawei（3）、packaging（3）、osat（2）、vietnam（2）、asic（2）、design services（1）、tsmc（5）、water（11）、eu chips act（1）、memory（5）、hbm（5）、south korea（2）、advanced packaging（3）、cowos（1）、ascend（1）、tpu（1）、broadcom（1）、hyperscalers（5）、cuda alternatives（1）、2nm（1）、dram（1）、subsidies（7）、submarine cables（10）、fiber optics（1）、us-china rivalry（3）、africa（3）、connectivity（4）、meta（7）、geopolitics（5）、subcom（1）、pcb（1）、ai servers（6）、thailand（5）、boi incentives（1）、odm（1）、market share（1）、liquid cooling（3）、johor（3）、optical transceivers（1）、nearshoring（2）、mexico（2）、foxconn（1）、china plus one（1）、power supply（1）、delta（1）、power（1）、rack density（1）、vertiv（1）、red sea（1）、houthi（1）、resilience（1）、reshoring（1）、tariffs（2）、silicon photonics（1）、co-packaged optics（1）、networking（2）、ai infrastructure（2）、india（13）、brazil（6）、smuggling（2）、singapore（2）、nvidia（9）、internet exchange（1）、northern virginia（1）、equinix（1）、drought（3）、singapore spillover（1）、electricity（1）、national computing hubs（1）、renewables（2）、regional policy（1）、transformers（1）、grid equipment（1）、lead times（1）、diesel generators（1）、air pollution（2）、virginia（2）、permits（1）、zoning（1）、community opposition（3）、historic sites（1）、spain（2）、aragon（1）、kenya（4）、geothermal（3）、cloud region（3）、g42（3）、gas turbines（1）、environmental justice（1）、memphis（1）、ai hub（1）、adani（1）、arizona（1）、amazon（3）、uae（6）、sovereign ai（14）、stargate（3）、nordics（1）、hydropower（3）、arctic（1）、dust（1）、moratorium（2）、land（1）、green data centres（1）、chile（3）、environmental court（1）、google（7）、grid（2）、ireland（1）、dublin（1）、uruguay（1）、natural gas（1）、utilities（1）、louisiana（1）、electricity demand（3）、data centers（11）、projections（2）、nuclear（3）、ppa（1）、microsoft（5）、restart（1）、smr（2）、molten salt（1）、washington state（1）、carbon emissions（2）、net zero（1）、scope 3（1）、construction（1）、data centres（3）、iea（1）、capex（2）、sovereign wealth（3）、ai investment（1）、mgx（1）、gpu financing（1）、private credit（2）、neocloud（2）、coreweave（2）、investment screening（1）、outbound investment（1）、ai（1）、softbank（1）、texas（1）、saudi arabia（3）、amd（1）、ipo（1）、bonds（1）、off-balance-sheet（1）、cfius（1）、export licenses（1）、books（8）、fair use（3）、digitization（1）、prehistory（3）、web crawling（3）、common crawl（2）、open data（1）、benchmark（3）、crowdwork（2）、mechanical turk（1）、copyright（12）、text and data mining（3）、opt-out（2）、eu（1）、local languages（11）、open science（1）、national library（1）、compensation（1）、open datasets（2）、robots.txt（1）、consent（2）、data provenance（1）、content licensing（9）、news（5）、openai（8）、stock images（2）、shadow library（3）、piracy（4）、the pile（2）、model weights（1）、arabic（2）、translation（2）、user-generated content（2）、platform（2）、academic publishing（1）、authors（2）、used books（2）、destructive scanning（1）、book trade（1）、opt-in（1）、jurisdiction（1）、generative ai（2）、platform liability（2）、video（2）、youtube（1）、creators（2）、voice（1）、performers（1）、union（3）、user data（3）、gdpr（2）、data protection（3）、x（1）、hugging face（2）、small language model（1）、synthetic data（2）、model collapse（2）、research（1）、conflict of interest（1）、evaluation（2）、pay per crawl（1）、publishers（3）、infrastructure（1）、settlement（1）、libgen（1）、intermediaries（2）、privacy（2）、acquisition（2）、distillation（2）、terms of service（1）、leaderboard（1）、data brokers（1）、anna's archive（1）、data marketplace（1）、data labeling（10）、crisis（1）、venezuela（1）、rural（1）、women（1）、poverty alleviation（1）、talent migration（3）、ai researchers（1）、rlhf（2）、expert annotation（2）、content moderation（6）、outsourcing（5）、colombia（1）、electronics assembly（1）、migrant workers（1）、covid（1）、platform work（3）、ratings（1）、gig work（1）、participatory research（1）、data workers（1）、platform exit（1）、conflict minerals（2）、3tg（2）、drc（3）、scale ai（1）、h-1b（1）、immigration（1）、visa（1）、korea（3）、language（2）、applications（2）、chatbot（3）、cloud（3）、compute（5）、open weights（9）、gulf（1）、content control（2）、registration（2）、europe（5）、eurohpc（1）、market concentration（1）、aws（1）、azure（2）、google cloud（1）、mistral（1）、asml（1）、agents（1）、diffusion（1）、qwen（1）、alibaba（1）、consulting（1）、system integration（1）、devices（3）、edge ai（1）、mediatek（1）、smartphone（2）、contractors（1）、illustration（1）、games（1）、adoption（5）、business（1）、ai pc（1）、npu（1）、qualcomm（1）、bytedance（1）、digital divide（4）、global south（1）、inequality（1）、income（1）、market（1）、bpo（2）、call center（1）、philippines（2）、search（2）、traffic（1）、education（1）、urban mining（2）、precious metals（2）、e-scrap（1）、recycling（3）、itad（2）、data center decommissioning（1）、refurbishment（1）、reuse（1）、cloud hardware（1）、e-waste trade（1）、basel（2）、e-waste（9）、statistics（1）、enforcement（1）、hardware lifecycle（1）、depreciation（1）、servers（1）、second-hand（1）、gpu（1）、repair（1）、import ban（1）、battery recycling（1）、second life（1）、magnet recycling（2）、hard drives（1）、extended producer responsibility（3）、disclosure（1）、wto（1）、trade（3）、hydrogen fluoride（1）、critical minerals（6）、alliance（1）、gallium（3）、germanium（2）、tax credit（1）、ai law（6）、g7（2）、code of conduct（1）、antimony（1）、rapidus（1）、united nations（1）、high-impact ai（1）、cobalt（1）、extraterritoriality（1）、eda（1）、transshipment（1）、export（1）、standards（1）、state law（1）、frontier ai（1）、labeling（1）、atmp（1）、gpu cloud（2）、compute subsidy（1）、permanent magnets（1）、import dependence（1）、it services（1）、layoffs（1）、fair pay（1）、surplus power（1）、crypto mining（1）、pakistan（1）、online freelancing（1）、internet shutdown（1）、bangladesh（1）、content regulation（1）、sri lanka（1）、platform registration（1）、social media ban（1）、nepal（1）、informal recycling（1）、personal data（2）、heavy rare earths（3）、private equity（1）、asia pacific（1）、pacific（1）、licensing（2）、indigenous data sovereignty（1）、speech data（1）、new zealand（2）、dfc（1）、china offtake（1）、lithium（2）、state-owned enterprise（1）、salar de atacama（1）、indigenous consultation（1）、cochilco（1）、tax incentives（1）、clean energy（1）、indigenous rights（1）、tiktok（2）、ai act（1）、risk-based（1）、remuneration（1）、training data（1）、children（1）、assembly test packaging（1）、itsi fund（1）、costa rica（1）、rigi（1）、investment incentives（1）、patagonia（1）、argentina（1）、regional languages（1）、cenia（1）、basel convention（1）、epr（1）、latin america（2）、domain names（1）、ai boom（1）、small island economy（1）、anguilla（1）、data work（1）、annotation（1）、informality（1）、exim（1）、greenland（1）、grid capacity（1）、iceland（1）、submarine cable（1）、arctic route（1）、cef digital（1）、digital sovereignty（2）、infiniband（1）、israel（3）、subsidy（1）、diversification（1）、military（1）、worker protest（1）、morocco（2）、mena（1）、refugees（1）、lebanon（1）、impact sourcing（1）、siting（1）、occupied territory（1）、chokepoint（1）、egypt（1）、transit fees（1）、turkey（1）、eu ai act（1）、fines（1）、dialects（1）、desalination（1）、khazna（1）、iran（1）、dual use（1）、satellite（1）、lobito corridor（1）、rail（1）、development finance（2）、export ban（1）、resource nationalism（1）、beneficiation（1）、dysprosium（1）、terbium（1）、supply diversification（1）、phosphogypsum（1）、tailings（1）、us-south africa（1）、ai factory（1）、pan-african（1）、wheeling（1）、solar（1）、eskom（1）、grid constraints（1）、bitcoin mining（1）、electricity export（1）、hyperscaler capex（1）、skills（1）、hausa（1）、igbo（1）、yoruba（1）、wolof（1）、pulaar（1）、telecom（1）、mental health（1）、teleperformance（1）、data annotation（1）、fair work（1）、uganda（1）、gulu（1）、west africa（1）、africa ai fund（1）、sovereign compute（1）、data sovereignty（1）、smart africa（1）、used eee imports（1）、eu weee（1）、mobile internet（1）、usage gap（1）、device affordability（1）。
- 讀物標籤篩選「產業鏈的層」（只看第一個標籤）：11 個值，80 / 80 筆讀物至少有一個（materials 10、chips 10、datacenter 6、energy 8、capital 2、data 5、labor 15、models 11、consumer 4、waste 4、governance 5）。
- linked_ids 有 70 條只單向記錄；網絡圖一律合併為無向邊。
- 南北分類（G77 成員）無法判斷的國家或地區：Taiwan；含這些國家的事件歸「無法判斷」。
- 南北分類：連結兩端涉及 42 個國家或地區，其中 7 個在不同分類下歸屬不同；兩種分類對連結的判斷有 6 條不一致。
- links.csv：42 列，網站使用 42 條。主要 flow：material 13、technology 10、capital 8、ideas 6、people 3、media 2。mechanism：commodity_chain 17、geopolitical 12、diffusion 4、litigation 2、boomerang 2、colonial 1、scale_up 1、burden_shifting 1、imposition 1、template 1。次要機制（mechanism_2）：commodity_chain 4、litigation 4、geopolitical 3、imposition 3、evasion 2、boomerang 1、translation 1。跨主題 21 條。

### 待查證項目

- 事件 `S6-T017` 上海微電子列入美國實體清單與 28 奈米曝光機計畫 (SMEE added to US Entity List and its 28nm scanner plan)
- 事件 `S6-T020` 北方華創躋身全球前六大設備商 (Naura becomes world's sixth-largest chip equipment maker)
- 事件 `S6-T021` ASML 供應商群聚移往東南亞 (ASML's suppliers expand en masse to Southeast Asia)
- 事件 `S6-T029` 台積電亞利桑那廠量產與投資擴至 1,650 億美元 (TSMC Arizona begins volume production; investment rises to US$165bn)
- 事件 `S6-T041` 日月光收購亞德諾檳城廠 (ASE acquires Analog Devices' Penang plant)
- 事件 `S6-T048` 台灣代工廠主導 AI 伺服器組裝 (Taiwanese ODMs dominate AI server assembly)
- 事件 `S6-T050` 中際旭創 800G 光模組與泰國設廠 (Innolight 800G optical transceivers and Thailand plant)
- 事件 `S6-T053` 台達泰國轉向 AI 資料中心電源與液冷 (Delta Electronics Thailand pivots to AI data-center power)
- 事件 `S6-T062` 墨西哥克雷塔羅資料中心聚落 (Querétaro data center cluster)
- 事件 `S6-T065` 變壓器與開關設備短缺 (Transformer and switchgear shortage)
- 事件 `S6-T066` 維吉尼亞資料中心柴油備用發電機 (Diesel backup generators at Virginia data centers)
- 事件 `S6-T081` Entergy 為 Meta Hyperion 新建三座燃氣電廠 (Entergy gas plants for Meta's Hyperion data center)
- 事件 `S6-T102` ImageNet 以群眾外包標註建立評測基準 (ImageNet crowdsourced benchmark)
- 事件 `S6-T155` 資料工作者調查計畫 (Data Workers' Inquiry)
- 事件 `S6-T175` ASML 領投 Mistral AI C 輪 (ASML leads Mistral AI Series C)
- 事件 `S6-T180` 聯發科天璣 9300 系列主打端側生成式 AI (MediaTek Dimensity 9300 on-device GenAI)
- 事件 `S6-T197` Iron Mountain 收購資料中心汰役商 ITRenew (Iron Mountain acquires ITRenew)
- 事件 `S6-T211` 中日釣魚台撞船事件後稀土對日出貨中斷 (China's rare earth shipment halt to Japan after Senkaku incident)
- 事件 `S6-T213` 日本對韓國半導體材料出口管制 (Japan's export controls on semiconductor materials to South Korea)
- 事件 `S6-T214` 礦產安全夥伴關係 (Minerals Security Partnership)
- 事件 `S6-T233` 美國限制並解除對中國 EDA 軟體出口 (US restricts, then lifts, EDA software exports to China)
- 事件 `S6-T268` 巴西參議院通過 AI 法案 PL 2338/2023 (Brazilian Senate passes AI bill PL 2338/2023)
- 概念 Sovereign AI（主權 AI）
- 跨國連結 `S6-L001`（S3-T006 → S6-T286）
- 跨國連結 `S6-L016`（S6-T286 → S6-T055）
- 跨國連結 `S6-L029`（S3-T162 → S6-T229）
- 跨國連結 `S6-L040`（S6-T231 → S6-T293）

## S7：外部課程大綱盤點

資料夾：`syllabi/S7-external`（不是主題資料：不要求時間軸與分期）

### 警告（0）

沒有發現格式問題。

### 說明

- 課程 57 門（大學部 48、研究所 9）；structure_type 為「待查證」的 1 門不算進統計，統計用大學部 47、研究所 9。
- 單元編碼照 `scripts/unit_stats.py`（網站移植在 `site/scripts/unit-codes.mjs`）：685 個單元中 154 個編不進任何類別（考試、假期、報告週等），不算位置。
- 和 `structures.md` 比對：類型總覽 9 類 × 大學部／研究所、3.1 表 20 個類別的課數與平均位置、3.3 表 36 格；全部一致。

### 待查證項目

23 門課的某些欄位含「待查證」：`S7-C002`、`S7-C003`、`S7-C004`、`S7-C006`、`S7-C008`、`S7-C012`、`S7-C013`、`S7-C016`、`S7-C020`、`S7-C021`、`S7-C023`、`S7-C024`、`S7-C026`、`S7-C028`、`S7-C032`、`S7-C037`、`S7-C040`、`S7-C042`、`S7-C043`、`S7-C046`、`S7-C047`、`S7-C051`、`S7-C055`
