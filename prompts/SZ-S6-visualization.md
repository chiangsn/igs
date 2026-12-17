# 後續任務：SZ — 把 S6（GenAI 產業鏈）加進視覺化網站

> 建立：2026-12-17（S0 撰寫）
> 開場：使用者在既有的 SZ session 貼上「下一個任務：請讀 `prompts/SZ-S6-visualization.md`」。

## 1. 這個任務是什麼

S6 是新的主題，八輪已經完成。照 S2–S5 的做法，用 `site/topic-config.json` 把 S6 加進網站。

S6 的資料：

| 項目 | 數量 |
|---|---|
| 事件（`timeline.csv`） | 306 筆 |
| 讀物 | 80 筆 |
| 案例 | 15 個 |
| 課堂活動 | 7 個 |
| 概念 | 32 個 |
| 區域報告（`regions/`） | 11 份，包括 `global.md` |
| 跨國連結（`links.csv`） | 42 條，附 `links-caveats.md` |

另外還有 `historiography.md`。

S6 和其他主題不同的地方：

1. **沒有分期**：使用者決定 S6 先不分期，所以 `overview.md` 沒有分期標題，`data/README.md` 也沒有分期分布那一行。網站要能在沒有分期的情況下正常顯示，例如不畫分期色帶，論點視圖改用年代或年份當橫軸。這不是資料錯誤，不要記成警告。
2. **組織架構是產業鏈的 13 層**：事件 `issue` 的第一個標籤是產業鏈的層，順序由上游到下游：

   `materials`、`equipment`、`chips`、`hardware`、`datacenter`、`energy`、`capital`、`data`、`labor`、`models`、`consumer`、`waste`、`governance`

   `governance` 是跨層的治理事件，例如出口管制、補貼法案、AI 法。

   **另外兩個檔案也用同一套 13 層**：
   - 讀物：`tags` 的第一個標籤；
   - 概念：`concepts.csv` 的 `layer` 欄。
3. **沒有統計表**，不用畫 `stats`。
4. **不做事件內的推導**：照 S3–S5。
5. **`country` 的寫法**：S6 把歐盟法規寫成 `Belgium`，國際組織的報告與公約寫秘書處所在地，例如 IEA 寫 `France`，ITU、巴塞爾公約寫 `Switzerland`，詳見 `data/README.md`。地圖上這些事件會落在秘書處所在地。如果這造成跨國連結的同國誤判，記下來轉告 S6。

## 2. 開工前先讀

1. `topics/S6-genai-supply-chain/STATUS.md`：每一輪的「要交給誰」，從第八輪往前讀到第六輪。
2. `topics/S6-genai-supply-chain/overview.md`：核心問題與產業鏈的敘事。
3. `topics/S6-genai-supply-chain/data/README.md`：13 層、`country` 的寫法、`links.csv`、區域報告。
4. `topics/S6-genai-supply-chain/data/links-caveats.md`。

## 3. 範圍

**要做：**

1. **基本設定**：S6 照預設的主題頁顯示，包括時間軸、地圖、讀物、概念、文件、區域報告、學術史、案例與活動。沒有分期，見第 1 節第 1 點。
2. **論點視圖「產業鏈」**：
   - 用 `issueGroups` 把 13 層的標籤各自對應成一組，依上游到下游的順序排列；
   - 呈現各層在哪些年份、哪些區域出現，例如層 × 區域的熱圖，可以看出 S6 的結論：北美掌握設計、資本、模型與雲端，東亞是製造與組裝的核心，南方各區域在礦產、勞動、廢棄物上和這條鏈相連；
   - 頁首放一句論點，照 overview 的意思寫：生成式 AI 不只是雲端上的軟體，而是一條橫跨全球的物質鏈，利益和負擔分配不均。
3. **讀物篩選**：用 `readingFacets` 依產業鏈的層篩選，順序同上。
4. **概念頁**：依 `layer` 欄分組顯示，順序同上。
5. **跨國連結**：
   - 「跨國連結」分頁應該會自動出現。確認 42 條都沒有錯誤，使用限制有顯示；
   - 寫 `networkNote`，內容取自 S6 的 `STATUS.md` 第六輪。
6. **首頁**：S6 的主題卡要正常顯示統計數字。

**不做：**
- 不修改 `topics/` 底下的任何檔案。資料有問題時，寫在 `site/STATUS.md`，由使用者轉告 S6。
- 不做事件內的推導。

## 4. 完成長什麼樣

- `npm run build` 在乾淨環境可以成功執行。S6 沒有結構性錯誤，「沒有分期」不會被報成錯誤，其他格式警告都已記在 `data-report.md`。
- S6 主題頁可以正常運作：論點視圖「產業鏈」、讀物的分層篩選、概念分組、跨國連結分頁。
- S1–S5 的頁面功能和更新前一樣。
- `site/README.md` 已加上 S6 的設定範例，並寫明沒有分期的主題怎麼處理。
- 已在本機預覽中檢查淺色模式、深色模式和手機寬度，瀏覽器 console 沒有錯誤。
- 已推到 `main`。使用者確認 Render 部署成功後，這項才算完成。

## 5. 寫在哪裡

只寫 `site/`。需要修改共用檔的地方，回報給 S0。

## 6. 規則

- **git 範圍**：這次 commit 以下內容：
  - `site/`
  - `topics/S6-genai-supply-chain/`
  - `syllabi/collected/`：使用者放的外部課程大綱資料，使用者決定要 commit；
  - 目前已修改或新增的共用檔：`CLAUDE.md`、`REGISTRY.md`、`狀態摘要.md`、`prompts/`。
- **S7 的資料夾**（`syllabi/S7-external/`）：如果已經出現，S7 可能還在進行中，先問使用者要不要 commit。
- **commit 前**：用 `git status` 確認沒有 `.html` 暫存檔被加入。
- **push 前先取得同意**：列出這次要 commit 的檔案清單和摘要，等使用者在對話中同意後才 push。

## 7. 回報

更新 `site/STATUS.md`。內容依序寫：

1. 做了什麼
2. 怎麼確認是對的：寫出可以重做的檢查
3. 結論
4. 未解問題
5. 要交給誰，或需要使用者決定的事：包括要轉告 S6 的資料問題

## 8. 時間估計

- **你的工作**：一輪。
- **使用者**：同意 push 約 5 分鐘；部署後看 S6 頁面約 30 分鐘。
