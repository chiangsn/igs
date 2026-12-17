# S6 資料說明

最後更新：2026-12-17（第三輪：補地理缺口）

## `timeline.csv`：306 筆事件

欄位照 `CLAUDE.md`：`id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources`

| 欄位 | 說明 |
|---|---|
| `id` | `S6-T001`–`S6-T243` 依 `issue` 第一標籤（產業鏈的層）排序，同一層內依 `year_start` 排序；`S6-T244`–`S6-T306` 是第三輪補地理缺口新增、接在檔尾（依南亞與大洋洲、拉美與北極、中東北非、撒哈拉以南非洲的順序）；之後新增的一律接在檔尾 |
| `year_start`／`year_end` | 單一時點兩者相同；仍在持續的寫 2026 |
| `region` | `CLAUDE.md` 的 11 個固定分類 |
| `country` | 受影響地在前，外部主要行動者在後。歐盟法規寫 `Belgium`（照 S3 的寫法）；國際組織報告與公約寫秘書處所在地（IEA：France；ITU、全球電子廢棄物監測、巴塞爾公約：Switzerland） |
| `lat`／`lon` | 事件地點的大約座標；部分以公司總部或國家中心代替 |
| `name` | `中文名稱 (English name)` |
| `type` | `CLAUDE.md` 的固定清單 |
| `issue` | 以 `;` 分隔。**第一個標籤是產業鏈的層**（13 個，使用者 2026-12-17 決定）：`materials`、`equipment`、`chips`、`hardware`、`datacenter`、`energy`、`capital`、`data`、`labor`、`models`、`consumer`、`waste`、`governance`。出口管制、補貼法案、AI 法等跨層治理事件的第一標籤是 `governance` |
| `outcome` | 發生什麼、規模數字（附年份）、在鏈上的意義；句中標「（待查證）」的共 21 筆（只有標記的那一部分未查證） |
| `linked_ids` | 本主題或 S1、S3 的事件 id，全部確認存在 |
| `sources` | 網址，以 ` ; ` 分隔；除了 S6-T102（ImageNet，只有 Wikipedia，已標待查證），每筆都至少有一個非 Wikipedia 來源 |

**各層筆數**：materials 23、equipment 8、chips 23、hardware 23、datacenter 20、energy 19、capital 14、data 51、labor 24、models 21、consumer 19、waste 17、governance 44。

**區域分布**：North America 71、East Asia 56、Global 38、Sub-Saharan Africa 26、Europe 25、Southeast Asia 23、Latin America & Caribbean 20、Middle East & North Africa 20、South Asia 16、Oceania & Pacific 8、Arctic 3。冰島歸在 Arctic（比照 S1 把挪威 Alta 歸 Arctic）。

**分期**：使用者決定第一輪先不分期，所以本檔暫時沒有分期分布行，`overview.md` 也沒有分期標題。

## `concepts.csv`：32 個概念

| 欄位 | 說明 |
|---|---|
| `concept` | 原文名稱（中文譯名） |
| `origin_region` | 起源區域，使用與 timeline 相同的 11 個固定區域，多個以 `;` 分隔 |
| `year` | 概念首次提出或制度化的大致年份；有疑義者在 `definition_zh` 說明。產業或政策用語沒有明確提出者的（Transshipment、Hyperscaler、Open weights、Data licensing market、Indigenous data sovereignty、Burden shifting），`year` 與 `key_authors` 留空 |
| `key_authors` | 主要提出者或推動者（人或機構），`;` 分隔 |
| `definition_zh` | 中文定義，並說明在 GenAI 產業鏈中怎麼用 |
| `layer` | 最相關的一層，用 timeline `issue` 的 13 個值 |
| `timeline_ids` | 說明這個概念的 S6 事件，` ; ` 分隔 |
| `sources` | 起源出處（DOI、arXiv、Open Library、官方網頁），` ; ` 分隔；沒有明確提出者的概念留空或指向專案內的檔案 |

概念大致依產業鏈由上游排到下游：整體視角（Anatomy of an AI System 至 Global value chain）、礦產與地緣政治（Critical minerals 至 Transshipment）、算力與能源（Hyperscaler 至 AI water footprint）、模型與資料（Sovereign AI 至 Indigenous data sovereignty）、勞動（Ghost work 至 Commercial content moderation）、消費與廢棄（Digital divide 至 E-waste），最後是跨段的 Burden shifting。

## `links.csv`：42 條跨國連結

欄位照 `link-typology.md` 第二版（`id,from_id,to_id,flow,mechanism,mechanism_2,direction,note_zh,sources`）。候選只取自 `timeline.csv` 的 `linked_ids`，依 `from_id` 事件年份編號 S6-L001–L040；依使用者決定加回的兩條邊界案例接在檔尾（S6-L041、L042）。21 條的一端是 S1 或 S3 的事件。使用限制見 `links-caveats.md`。

## 區域報告（`../regions/`）

11 個區域各一份，檔名照 S3、S5（`north-america.md` 等）。每份有「在鏈上的位置」「主要主題」「概念框架」「跨區連結」四節，敘事只根據事件 outcome 撰寫；文末的事件表由 `timeline.csv` 自動產生（依 year_start 排序）。本主題沒有 `readings.csv`，所以沒有「重要文獻」一節。

## 資料來源

- 每筆事件的來源都寫在 `sources` 欄，蒐集日期 2026-12-17。
- 主要的官方與資料來源：USGS 礦產商品摘要、IEA《Energy and AI》（2025）、LBNL 2024 美國資料中心用電報告、全球電子廢棄物監測 2024、Stanford AI Index 2025、美國司法部與商務部公告、中國商務部與網信辦公告、EUR-Lex、企業新聞稿與年報、TrendForce 等產業新聞。
- 專案裡只記錄網址；查證時抓下的全文與 PDF 只暫存在工作用的暫存資料夾，沒有放進專案資料夾（有版權）；查證腳本與紀錄見 `../verification/`。
