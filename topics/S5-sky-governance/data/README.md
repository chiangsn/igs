# S5 資料說明

最後更新：2026-12-17（第三輪）

## 檔案

| 檔案 | 筆數 | 內容 |
|---|---|---|
| `timeline.csv` | 256 | 事件時間軸 |
| `concepts.csv` | 32 | 關鍵概念 |
| `space-objects-by-owner.csv` | 130 | 各擁有者的在軌物體數（CelesTrak） |
| `payloads-by-year.csv` | 70 | 每年發射的酬載，依擁有者分組，另列大型星系（CelesTrak） |
| `debris-events.csv` | 7 | 反衛星試射與碰撞產生的碎片數（CelesTrak） |
| `scripts/satcat_summary.py` | — | 產生上面三份統計表的腳本 |
| `links.csv` | 90 | 跨國連結（第三輪），依 `link-typology.md` 標記 |
| `links-caveats.md` | — | 跨國連結的使用限制 |

## `timeline.csv`

欄位照 `CLAUDE.md`：`id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources`

- **`issue`**：第一個標籤一定是三種作為之一：`passage`（穿越與佔用）152 筆、`observation`（從上方觀看與傳輸）65 筆、`modification`（改造天空本身）39 筆。之後是領域標籤，最常見的是 sovereignty 110、airspace 56、Global South 53、space law 52、civil aviation 39、commercialization 39、drones 36、arms control 35、satellites 32、debris 32。
- **`type`**：policy 81、other 23、treaty 21、publication 16、institution 14、program 13、conference 12、disaster 11、technology 10、lawsuit 10、war 1、movement 1。
  - `other` 多半是穿越事件，例如擊落、飛越、氣球，它們不屬於固定清單中的任何一類。
- **`region`**：
  - 國際條約、聯合國決議、全球性倡議標 `Global`，共 83 筆，`country` 寫締約地、機構所在地或主要推動國。
  - 區域性的條約標在該區域，例如 1926 年伊比利美洲航空公約、1928 年哈瓦那公約標 Latin America & Caribbean。
  - 南高加索（納卡）歸在 Europe。
- **`country`**：受影響地在前，外部的主要行動者在後。
  - 飛越與擊落：被飛越國，或航空器所屬國與罹難者國在前；開火國或施放國在後。例如 U-2 事件寫 `Soviet Union; United States`，MH17 寫受影響國在前。
  - 無人機攻擊：受攻擊國在前，例如葉門 2002 年寫 `Yemen; United States`。
  - 兩方對等時依 `actors` 的順序。**這個順序不代表誰是侵略者或受害者。**
  - 一筆（S5-T088 JARUS）沒有單一所在國，`country`、`lat`、`lon` 留空。
- **`linked_ids`**：144 筆有連結。引用其他主題的 id：S2-T047、S2-T109、S2-T111、S2-T211、S3-T047、S3-T099、S3-T115、S3-T153、S3-T158、S3-T167、S3-T168、S3-T174、S3-T184、S3-T186、S3-T192、S3-T203、S3-T206、S3-T209、S4-T107。
- **`sources`**：每筆至少有一個非 Wikipedia 來源，而且非 Wikipedia 的來源排在前面（腳本檢查）。
- **待查證**：5 筆在 `outcome` 結尾標「待查證」，清單見 `STATUS.md`。

**分期分布**（依 year_start）：1945 前 8 筆；1945–66 年 23 筆；1967–91 年 39 筆；1992–99 年 25 筆；2000–18 年 69 筆；2019 年後 92 筆。

**區域分布**：Global 83、East Asia 34（其中台灣 4）、Europe 31、North America 23、Middle East & North Africa 22、Latin America & Caribbean 17、Sub-Saharan Africa 12、South Asia 11、Southeast Asia 9、Oceania & Pacific 8、Arctic 6。

### 與其他主題重複或相關的事件

本主題不重收其他主題已有的事件，改在 `linked_ids` 引用：

| 其他主題的事件 | 本主題的處理 |
|---|---|
| S2-T047 美國在巴基斯坦的無人機攻擊 | 不重收；白沙瓦高等法院判決（T107）、聯合國報告（T099、T109）等引用它 |
| S3-T158 Starlink 在烏克蘭 | 不重收；伊朗 Starlink 案（T175、T189）引用它 |
| S3-T174 波灣戰爭的 GPS | 不重收；GPS 選擇可用性（T078）、北斗三號（T148）引用它 |
| S3-T153 Loon 在肯亞 | 不重收；ITU 的 HAPS 頻譜規則（T073）引用它 |

## `links.csv`（跨國連結）

- 欄位照 `link-typology.md`：`id,from_id,to_id,flow,mechanism,mechanism_2,direction,note_zh,sources`，id 為 `S5-L001`–`S5-L090`，依起點年份排序。
- 候選來自 `timeline.csv` 的 `linked_ids` 共 220 對：兩端都是 Global 的 44 對、兩端 `country` 相同的 14 對不收；其餘 162 對逐一判斷，收 90 條。
- `mechanism`：scale_up 23、geopolitical 22、template 14、evasion 8、contestation 7、litigation 5、diffusion 5、imposition 2、commodity_chain 2、colonial 1、memory 1。
- 第一個 `flow`：ideas 53、technology 24、media 6、material 4、people 2、capital 1。
- 13 條填了 `mechanism_2`；1 條 `mutual`；27 條的 `sources` 註明「待查證」；16 條引用其他主題的事件。
- 使用者已決定 S5 的跨國連結只供內部參考。使用限制見 `links-caveats.md`。
- **事件內的推導**：S5 的多國事件，外部行動者多半是攔截國、出口國、發射國或衛星業者母國，不一定是負擔轉嫁的加害方。`link-typology.md` 第 9 節目前只對 S1、S2 做事件內推導，S5 照 S3、S4 不推導。

## 三份統計表（CelesTrak）

- **來源**：`https://celestrak.org/pub/satcat.csv`（衛星目錄）與 `https://celestrak.org/satcat/sources.php`（擁有者代碼），2026-12-17 下載。目錄共 71,673 個物體，最新一筆是 2026-12-16 發射。
- **重做**：`python -I scripts/satcat_summary.py satcat.csv sources.html . 2026-12-17`。原始檔約 6.8 MB，沒有放進專案。
- **定義**：
  - 「在軌」是指沒有 `DECAY_DATE`、而且 `ORBIT_CENTER` 為 EA（環繞地球）。
  - 擁有者是 CelesTrak 的登記擁有者代碼，`CIS` 代表蘇聯與俄羅斯。

### `space-objects-by-owner.csv`

欄位：`owner_code,owner_name,payloads_total,payloads_on_orbit,rocket_bodies_on_orbit,debris_on_orbit,unknown_on_orbit,total_on_orbit,as_of`

前三名的在軌物體：美國 18,638（其中酬載 14,042），蘇聯／俄羅斯 6,632，中國 6,256。

### `payloads-by-year.csv`

欄位：`year,united_states,soviet_union_russia,china,europe,japan,india,others,total,starlink,oneweb,kuiper,qianfan,guowang`

- 以發射年份計算的酬載數（不分是否仍在軌）。
- `europe` 包括 ESA、EUMETSAT、EUTELSAT，以及法、德、英、義、西各國，所以 OneWeb（英國登記）算在 europe。
- 後五欄依物體名稱前綴計算（STARLINK、ONEWEB、KUIPER、QIANFAN、HULIANWANG＝國網），只是概略值。
- 2026 年的資料只到 12 月 16 日，不完整。

### `debris-events.csv`

欄位：`event_zh,kind,country,event_date,satcat_name,debris_cataloged,debris_on_orbit,as_of`

| 事件 | 已編目碎片 | 至今仍在軌 | 對應事件 |
|---|---|---|---|
| 美國擊毀 Solwind（1985） | 284 | 0 | T060 |
| 中國擊毀風雲一號 C（2007） | 3,532 | 2,307 | T087 |
| 美國擊毀 USA 193（2008） | 174 | 0 | T089 |
| Iridium 33 與 Kosmos 2251 碰撞（2009） | 656＋1,714 | 115＋604 | T094 |
| 印度擊毀 Microsat-R（2019） | 129 | 0 | T135 |
| 俄羅斯擊毀 Kosmos 1408（2021） | 1,806 | 3 | T162 |

**限制**：
- 只計算名稱以「<母體> DEB」開頭的編目物體，沒有編目的小碎片不在內。
- 各來源的碎片數會因統計日期與方法不同而有差異，例如中國 2007 年試射常被引為「3,000 多件」，2021 年俄羅斯試射常被引為「1,500 件以上」。
- 在軌數高低主要反映試射高度：低軌試射（印度、美國）的碎片很快墜落，高軌試射（中國）的碎片會存留數十年。

## 給 SZ 的說明

- 分期標題與上面的分期分布一致，格式照 `CLAUDE.md`。
- `issue` 的第一個標籤可以用來做三種作為的分組或篩選。
- 三份統計表是小型 CSV，可以直接畫圖：每年發射數（堆疊長條，Starlink 另外標出）、各國在軌物體（前十名）、碎片事件（長條圖）。
- 跨國連結（`links.csv`）會在第三輪做。
