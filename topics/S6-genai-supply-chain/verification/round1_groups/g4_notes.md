# 第 4 組 notes：待查證、未收、被擋網址

## 工作條件說明
- 蒐集途中 WebSearch 共用額度（200 次）用完，M 層後半（AI 行動計畫、MSP、美烏協議、關鍵原物料法、232、AI 法等）改用 WebFetch 直接打開已知的官方網址核對，沒有再做關鍵字搜尋。因此部分子產業的地理覆蓋較少，見下方「缺口」。
- 每筆事件的 sources 都是實際打開過、內容相符的網址。例外只有 G4-059 MSP 的第二個來源是 Wikipedia（只當線索，放在最後）。
- 網址被擋時，改用同一事件的其他來源（見下方被擋清單）。

## timeline 中標「待查證」或需要注意的項目
| id | 項目 | 問題 |
|---|---|---|
| G4-016 | 日本 GENIAC 啟動年份 | METI 2024 年 2 月的新聞稿（meti.go.jp）回傳 403。GENIAC 官網沒有寫總體啟動年份，「2024 年 2 月」只出自搜尋結果摘要和 OECD.AI 頁面的網址。已在 outcome 註明「待查證」 |
| G4-059 | 礦產安全夥伴關係 | 美國國務院頁面（state.gov、2021-2025.state.gov）都回傳 403。只用 IEA 政策頁確認是 2022 年成立和成員名單；「2022 年 6 月」與「2026 年由 FORGE 接替」出自 Wikipedia，已註明待查證 |
| G4-006 | Kimi K2 發布月份 | Hugging Face 模型卡沒有寫原始發布日，只有 2025.7.15 起的更新紀錄，所以月份寫「2025 年 7 月」 |
| G4-007 | HyperCLOVA X 發布日期 | Naver Cloud 部落格只寫「2023 年」發布，沒有確切日期。搜尋結果中另一說法是 2024 年 4 月才推出多語版本 |
| G4-012 | Accenture | 59 億美元與總訂單 806.2 億美元都出自 SEC 8-K 附件（已打開核對）；「約 7%」是本組自行計算 |
| G4-026 | 聯發科效能數據 | 每秒 22 token 等是廠商自報的數字，沒有獨立測試 |
| G4-009/010 | Qwen 下載量 | 阿里巴巴自報的數字和 Hugging Face 的統計口徑不同，已並列 |
| G4-029 | 菲律賓 CXAP 數據 | 產業協會自報，已和 IMF 的評估並列 |

## 沒有收進 timeline 的項目（範圍內但查不到可核對的來源）
- **聯合國獨立國際 AI 科學小組與全球 AI 治理對話（2025）**：un.org、press.un.org 頁面都回傳 403 或 404，Wikipedia 也是 404。沒有打開可核對的頁面，所以沒有收錄。
- **美國晶片法案在 AI 時代的新發展**（例如 2025 年政府入股 Intel）：搜尋額度用完，沒有查證，所以沒有另立事件，只在 M1 引用 S3-T155。
- **韓國 2025 年 4 月 33 兆韓元半導體支援方案**：搜尋結果摘要（引述路透）提到這項方案，但 fidelity.com 的轉載頁打開時內容沒有載入。只收錄 K-Chips 法修正。
- **華為雲、阿里雲的個別事件**：只有 Synergy 市佔數字（阿里雲 4%）可以核對，華為雲沒有查到。
- **法國國家主權 AI 計畫**（例如 2025 年 AI 行動峰會的投資承諾）：沒有查到，J5 只用 Mistral 帶過。
- **蘋果的終端 AI 晶片／Apple Intelligence**：沒有查到，K2 只收高通、聯發科和 Counterpoint 的資料。
- **印度 BPO 受 AI 衝擊**：沒有查到，K3 只收菲律賓。
- **拉美的 LatamGPT**：只打開官網（https://www.latamgpt.org/），網頁沒有寫發布日期和開發機構（聯絡信箱是 cenia.cl），所以沒有收進 timeline，列為待查證。
- **Agbogbloshie 2021 年拆除**：已有 S1-T057，沒有重複收錄；L3 事件引用 S1-T057。

## 地理缺口
- 本組 69 筆事件中，**拉丁美洲和大洋洲都是 0 筆**；中東 2 筆（阿聯、沙烏地），非洲 1 筆（南非 Lelapa AI），南亞 2 筆。搜尋額度恢復後，建議補查：拉美的 AI 使用率與 LatamGPT、墨西哥／智利的電子廢棄物、澳洲的稀土回收（例如 Lynas）或資料中心汰換、肯亞的 BPO 與 AI（S3-T160 已收內容審查員案）。

## 被擋或無法讀取的網址
| 網址 | 原因 | 替代來源 |
|---|---|---|
| https://www.state.gov/minerals-security-partnership/ | 403 | IEA 政策頁 |
| https://2021-2025.state.gov/minerals-security-partnership/ | 403 | 同上 |
| https://www.chinalawtranslate.com/en/ai-labeling/ | 403 | 網信辦原文 cac.gov.cn |
| https://pib.gov.in/PressReleasePage.aspx?PRID=2012375 | 403 | inc42 |
| https://www.pmindia.gov.in/en/news_updates/cabinet-approves-ambitious-indiaai-mission-to-strengthen-the-ai-innovation-ecosystem/ | 403 | inc42 |
| https://www.pmindia.gov.in/en/news_updates/giant-leap-for-india-semiconductor-mission-cabinet-approves-three-more-semiconductor-units/ | 403 | inc42 |
| https://investor.asml.com/news-releases/news-release-details/asml-mistral-ai-enter-strategic-partnership | 403 | mistral.ai 官方公告 |
| https://www.scmp.com/...（大基金三期） | 403 | The Star（轉載路透） |
| https://www.business-standard.com/...（大基金三期） | 403 | 同上 |
| https://www.meti.go.jp/english/press/2024/0202_001.html | 403 | geniac.meti.go.jp |
| https://www.businesswire.com/news/home/20220125006249/en | 403 | Network World |
| https://www.theregister.com/2025/02/07/amazon_q4_fy_2024/ | 轉址到 tollbit（付費爬蟲閘道），沒有處理 | Deep Quarry（引述 10-K） |
| https://www.theregister.com/2024/05/28/china_semiconductor_big_fund_3/ | 同上 | The Star |
| https://www.federalregister.gov/documents/2025/04/16/2025-06591/... | 轉址到 unblock 驗證頁，沒有處理 | Federal Register 公開 API（JSON） |
| https://www.nature.com/articles/s43588-024-00712-6 | 轉址到登入頁 | Crossref API＋Scientific American |
| https://www.un.org/global-digital-compact/en/ai | 403 | 無（該事件未收錄） |
| https://press.un.org/en/2025/ga12709.doc.htm | 頁面沒有載入 | 無 |
| https://www.nasdaq.com/press-release/iron-mountain-to-acquire-itrenew-2021-12-10 | 逾時 | Network World |
| https://recyclingtoday.com/news/iron-mountain-closes-acquisition-of-itrenew | 內容是空的 | Network World |
| https://globalewaste.org/ | 逾時 | ITU GEM 2024 頁面 |
| https://senseable.mit.edu/monitour/ | 憑證錯誤 | 沒有列入 media |
| https://www.welcome-to-sodom.com/ | 網頁沒有片名以外的資訊，無法確認年份與導演 | 沒有列入 media |
| https://www.ewastemonitor.info/ | 連線被重設 | ITU GEM 2024 頁面 |
| https://www.anthropic.com/economic-index | 互動頁面沒有載入內容 | 改用 2025 年 9 月報告頁 |

## 給合併者的備註
- issue 的第一個標籤：J 層用 `models`（含 J6 中國內容管制，第二個標籤是 governance），K 層用 `consumer`，L 層用 `waste`，M 層用 `governance`。
- 各子產業對應的 id：J1 001–002；J2 003–007；J3 008–010；J4 011–012；J5 013–017；J6 018–019；K1 020–024；K2 025–027；K3 028–031；K4 032–033；K5 034–036；L1 037–038；L2 039–040；L3 041–045；L4 046–050；M1 051–055；M2 056–058；M3 059–062；M4 063–067；M5 068–069。
