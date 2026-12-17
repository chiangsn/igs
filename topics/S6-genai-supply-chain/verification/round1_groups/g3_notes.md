# 第 3 組 notes：待查證、查不到、被擋的來源（2026-12-17）

## 蒐集條件
- WebSearch 額度與其他組共用，中途多次用完（每小時約補 100 次），部分項目改用已知網址直接開啟；仍有幾項未能補查（見下）。
- 每筆事件的 sources 都是實際開啟過、內容相符的網址；PDF 以 WebFetch 下載後用 pypdf 抽文字核對（著作權局 Bartz 摘要、Getty 判決書、日本文化廳概要、Mozilla 報告、AI4Bharat 報告）。

## timeline 中標「待查證」的 9 筆
| id | 待查證內容 |
|---|---|
| G3-015 Nvidia–Anna's Archive | Tom's Hardware 只讀到標題；500 TB、Adobe 等細節來自搜尋摘要（TorrentFreak 連線被重置）。 |
| G3-021 ANI v. OpenAI | CMS 追蹤頁的頁面日期（2025-06-25）與內容（寫到 2026-07）不一致；2026 年 7 月駁回暫時禁制令一事需以德里高等法院紀錄核對。 |
| G3-022 日本第 30 條之 4 | 文化廳概要未寫條文加入年份；「2018 年修法」待查證。 |
| G3-023 歐盟 DSM 指令 | EUR-Lex 網頁（三種網址）WebFetch 與 curl 皆讀不到內文；第 3、4 條內容與 4(3) 機器可讀保留未能直接核對，只確認指令名稱與 2019-04-17 日期（執委會網頁）。 |
| G3-027 SAG-AFTRA 罷工 | PC Gamer 只讀到標題與副標；95% 票數、同意與揭露條款細節未能核對（NPR 逾時）。 |
| G3-033 Masakhane | 官網未寫成立年份；year_start=2019 待查證。 |
| G3-044 ImageNet | 只有 Wikipedia（49,000 人、167 國、1,400 萬張）；Princeton 新聞 403、ImageNet 2010 簡報（image-net.org／stanford）連線逾時。 |
| G3-052 Data Workers' Inquiry | 網站未寫啟動年份；year_start=2024 待查證。 |
| G3-053 Remotasks 退出 | 肯亞部分已核對；奈及利亞、巴基斯坦同遭切斷只來自 Rest of World 報導的轉述（nordot 404），原文未開啟。 |

## 其他未收或待補
- **書籍海外收購**：已確認 Anthropic 向英國 World of Books 購書（Euronews 依華盛頓郵報）。The Atlantic 報導新加坡 2077AI 曾徵求數千本專業書籍（只見於搜尋摘要，Atlantic 無法抓取），未收為事件。其他國家（印度、東歐等）的舊書收購報導沒有找到。
- **菲律賓 Remotasks／Scale 標註工作**：Washington Post 2023 報導 403，未收；菲律賓目前只出現在 sections 文字。
- **Axel Springer–OpenAI（2023）**：Axios 403，未收。
- **Reddit–Google「每年」6,000 萬美元**：CBS 只寫約 6,000 萬美元，未說明每年；Reuters 原文未開啟。
- **Mercor 付給承包者比例（60–70%）、Surge AI 是否曾對外募資**：來源互相矛盾或未開啟，未寫入。
- **LMArena 2025 募資金額**：未查到。
- **LinkedIn 2025 年 11 月擴大到歐盟等地**：只見搜尋摘要（Malwarebytes、Yahoo），未開啟，事件只寫 2024 年部分。
- **I5 硬體鏈**：AI 伺服器組裝（台灣、墨西哥等）與晶圓廠移工的專門報導未能蒐集；馬來西亞電子業移工強迫勞動也未查。
- **I6**：印度 H-1B 申請者比例、各國其他人才計畫（加拿大、英國、阿聯等）未查。
- **H9**：MMLU、Scale SEAL 排行榜、評測新創的市場數字未查。
- **H6**：除 GMI 外，Technavio（2024–29 增加 73.3 億美元）、BCC（2022 年 18 億美元）等估計只見於搜尋摘要，未開啟，未寫入 sections。

## 被擋的網址
| 網址 | 原因 |
|---|---|
| https://www.washingtonpost.com/world/2023/08/28/scale-ai-remotasks-philippines-artificial-intelligence/ | 403 |
| https://www.jurist.org/news/2026/07/judge-approves-record-1-5-billion-settlement-involving-anthropic/ | 403 |
| https://www.axios.com/2024/05/22/openai-news-corp-content-licensing-deal | 403 |
| https://www.axios.com/2023/12/13/openai-chatgpt-axel-springer-news-deal | 403 |
| https://www.shutterstock.com/press/20508 | 403 |
| https://www.cbc.ca/news/entertainment/harpercollins-using-books-ai-1.7387580 | 403 |
| https://petapixel.com/2025/01/13/ai-companies-are-paying-content-creators-for-their-unpublished-videos | 403 |
| https://www.fastcompany.com/91591196/ai-companies-buying-used-books-by-thousands | 403 |
| https://mbzuai.ac.ae/news/meet-jais-the-worlds-most-advanced-arabic-large-language-model-open-sourced-by-g42s-inception/ | 403 |
| https://pib.gov.in/PressReleasePage.aspx?PRID=2182427 | 403 |
| https://www.ithome.com.tw/news/162312 | 403 |
| https://www.computerweekly.com/feature/Sea-Lion-explained-Southeast-Asias-first-large-language-model | 403 |
| https://radar.cloudflare.com/ai-insights | 403 |
| https://www.mozillafoundation.org/en/research/library/generative-ai-training-data/common-crawl/ | 403（改用同機構 PDF） |
| https://www.princeton.edu/news/2025/10/03/hallways-princeton-fascination-human-mind-unlocked-power-deep-learning | 403 |
| https://pulitzercenter.org/stories/how-ai-industry-profits-catastrophe | 403 |
| https://www.nytimes.com/2023/12/27/business/media/new-york-times-open-ai-microsoft-lawsuit.html | 工具無法抓取 nytimes.com |
| https://www.theatlantic.com/technology/archive/2023/09/books3-database-generative-ai-training-copyright-infringement/675363/ | 工具無法抓取 theatlantic.com（Books3 作者查詢工具未能確認） |
| https://www.theverge.com/features/23764584/ai-artificial-intelligence-data-notation-labor-scale-surge-remotasks-openai-chatbots | 工具無法抓取 theverge.com |
| https://www.theregister.com/2024/05/09/stack_overflow_banning_users_who/ | 302 轉址至 TollBit 收費閘道（tollbit.theregister.com），未跟隨 |
| https://www.theregister.com/2025/05/22/irish_data_protection_commission_gives/ | 同上，TollBit |
| https://www.twobirds.com/en/insights/2024/china/liability-of-ai-service-providers-for-copyright-infringement | HTTP 402 Payment Required |
| https://www.nature.com/articles/s41586-024-07566-y | 轉址至登入頁（改用牛津 OATML 頁面） |
| https://kwm.com/global/en/insights/latest-thinking/china-s-first-case-on-aigc-output-infringement-ultraman.html | 轉址至 landing 頁 |
| https://eur-lex.europa.eu/eli/dir/2019/790/oj（及 legal-content HTML 版） | 回傳空白內容，curl 下載 0 位元組 |
| https://www.npr.org/2025/06/25/nx-s1-5445242 、 https://www.npr.org/2025/06/11/nx-s1-5174160/video-game-strike-sag-aftra-agreement 、 https://www.npr.org/2023/12/27/1221821750/... | 連線逾時 |
| https://torrentfreak.com/?p=276172 、 https://torrentfreak.com/anti-piracy-group-takes-prominent-ai-training-dataset-books3-offline-230816/ | 連線被重置 |
| https://image-net.org/static_files/papers/ImageNet_2010.pdf | 連線逾時 |
| https://fair.work/wp-content/uploads/sites/17/2025/05/Fairwork-Cloudwork-Report-2025-FINAL.pdf | 404（2025 版評比分數未能核對，改用 2023 版） |
| https://restofworld.org/2024/scale-ai-remotasks-banned-nigeria-pakistan/ 、 https://nordot.app/1146574091809095977 | 404 |

註：The Register 的 TollBit 轉址與 twobirds 的 HTTP 402，本身就是 H1「收費爬取」已在運作的例子，可作為課堂材料。

## 建議的跨主題連結
- G3-048（Sama 肯亞標註）、G3-050（非洲審核員工會）→ S3-T160（肯亞審核員控告 Meta 與 Sama）。
- G3-060（剛果對 Apple 刑事告訴）→ S1-T054（剛果手工鈷礦）。
- G3-028、G3-029（Meta、X 歐盟用戶資料）→ S3-T148（GDPR）。
- G3-023（歐盟 DSM 指令）→ S3-T162（歐盟 AI 法）。
- G3-056（中國標註產業政策）→ S3-T144（中國製造 2025）。
