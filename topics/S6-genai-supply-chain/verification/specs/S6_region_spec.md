# S6 補地理缺口：蒐集規格

專案：IGS 課程「GenAI 產業鏈」主題。今天 2026-12-17。說明一律繁體中文（台灣用語）。
目前 `C:\research\IGS_course_development\topics\S6-genai-supply-chain\data\timeline.csv` 有 243 筆事件，偏重北美與東亞。你的任務是替指定區域**補新事件**，讓這些地方在產業鏈各層的位置被看見。**先讀這份 timeline.csv（至少 name、country、issue 欄），不要重複已有事件**；也不要重複 S1、S3 已有的事件（可以在 linked_ids 引用）：
- S1：`C:\research\IGS_course_development\topics\S1-global-env-justice\data\timeline.csv`
- S3：`C:\research\IGS_course_development\topics\S3-technology-history\data\timeline.csv`

產業鏈 13 層與 `issue` 第一標籤：materials（礦產與上游材料）、equipment（半導體設備）、chips（晶片設計與製造）、hardware（伺服器、網路、海底電纜、物流、走私）、datacenter（資料中心開發、選址爭議、國家級布局）、energy（電力、核能、再生能源、用水）、capital（資本、主權基金、投資審查）、data（訓練資料、授權、在地語言語料、著作權）、labor（標註、內容審核、硬體鏈勞工、人才流動）、models（雲端、模型公司、開放權重、主權 AI、內容管制）、consumer（使用普及、裝置、受衝擊產業如 BPO、數位與語言落差）、waste（汰換、電子廢棄物流向、回收）、governance（出口管制、補貼、關鍵礦產策略、AI 法、電子廢棄物規範）。
**新事件要盡量分散到不同層**，不要全是礦產或全是資料中心。

## 產出（寫在本檔同一資料夾，檔名前綴 `r<組號>_`）

1. `r<N>_timeline.csv`：欄位 `id,year_start,year_end,region,country,lat,lon,name,type,issue,actors,outcome,linked_ids,sources`，id 暫用 `R<N>-01` 起。用 Python csv 模組寫。
2. `r<N>_overview_add.jsonl`：每筆新事件一行，給 overview 的補充句：`{"id":"R1-01","code":"E1","text":"一到兩句繁中，說明這個地方在這一段鏈上的位置，數字附年份與出處網址（格式：（年份，https://...））"}`。`code` 用下列子產業代號之一：A1 採礦、A2 精煉與分離、A3 特殊原料、A4 半導體材料、B1–B4 設備、C1 EDA 與 IP、C2 AI 晶片設計、C3 軟體生態、C4 晶圓代工、C5 記憶體、C6 先進封裝與測試、D1 伺服器組裝、D2 零組件、D3 網通與光通訊、D4 海底電纜與骨幹網路、D5 物流與灰色市場、E1 開發與營運、E2 營建與設備、E3 選址與在地爭議、E4 國家級布局、F1 電力與電網、F2 核能、F3 再生能源與碳排、F4 用水、G1 雲端業者資本支出、G2 主權基金與海灣資本、G3 新興 GPU 雲與融資、G4 投資審查、H1 網路爬取、H2 內容授權交易、H3 書籍、H4 影音、H5 使用者資料、H6 資料經紀、H7 在地語言與主權語料、H8 合成資料與蒸餾、H9 評測基準、H10 著作權訴訟與法制、I1 資料標註平台、I2 RLHF 與專家標註、I3 內容審核與紅隊、I4 勞工組織與訴訟、I5 硬體鏈勞工、I6 研究人才流動、J1 雲端平台、J2 基礎模型公司、J3 開放權重、J4 應用層、J5 主權 AI、J6 內容管制、K1 使用與普及、K2 裝置、K3 受衝擊的產業、K4 內容與廣告、K5 落差與語言、L1 汰換與二手市場、L2 資產處置、L3 電子廢棄物流向、L4 回收與城市採礦、M1 半導體補貼、M2 AI 擴散規則與產業政策、M3 關鍵礦產聯盟、M4 AI 法、M5 電子廢棄物規範。
3. `r<N>_notes.md`：被擋網址（網址＋原因）、找不到來源而沒收的線索。

## 欄位規則

- `region` 只能用：East Asia / Southeast Asia / South Asia / Middle East & North Africa / Sub-Saharan Africa / Europe / North America / Latin America & Caribbean / Oceania & Pacific / Arctic / Global。
- `country`：英文國名，`;` 分隔；受影響地在前，外部主要行動者（企業母國、投資國）在後。國際組織不寫進 country。
- `name`：`中文名稱 (English name)`。`type` 只能用：movement / disaster / lawsuit / policy / treaty / conference / publication / war / institution / program / technology / other。
- `issue`：`;` 分隔，第一個是上面 13 個層標籤之一，之後加英文小寫關鍵字。
- `outcome`：中文 1–3 句：發生什麼、規模數字（附年份）、在鏈上的意義（價值或負擔落在哪）。
- `sources`：網址 ` ; ` 分隔，每筆至少一個非 Wikipedia 來源；Wikipedia 只當線索，放最後。

## 查證規則（這一輪比上一輪嚴格）

- **每個來源網址都必須實際用 WebFetch（或 curl）打開全文，確認內容相符**；不能只憑搜尋結果摘要。outcome 裡每一個數字和日期都要在你打開的來源全文中找得到（單位換算可以，例如 US$1.5 billion = 15 億美元）。
- 找不到可開的來源，就不要收那筆事件（記進 notes），不要用「待查證」湊數。
- WebSearch 額度有限，**全組最多用 25 次**；優先用你知道的官方網址（政府、企業新聞稿、國際組織報告）直接打開。
- 數字寫資料年份；不同估計並列。只寫有公開來源支持的企業事實，不做財務分析。
- 被擋（403、付費牆、驗證碼、登入）不重試多次、不處理登入。
- 不做 git，不寫 scratchpad 以外的任何地方。

## 回報

最後簡短回報：檔案路徑、新增筆數、各層分布、各國分布、被擋來源、WebSearch 用量。不要貼檔案內容。
