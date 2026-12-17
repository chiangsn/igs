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

