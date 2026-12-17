# 後續任務：SZ — 把 S5（跨國天空的科技治理）加進視覺化網站

> 建立：2026-12-17（S0 撰寫）
> 開場：使用者在既有的 SZ session 貼上「下一個任務：請讀 `prompts/SZ-S5-visualization.md`」。

## 1. 這個任務是什麼

S5 是新的主題，三輪已經完成。照 S2–S4 的做法，用 `site/topic-config.json` 把 S5 加進網站。

S5 的資料：

| 項目 | 數量 |
|---|---|
| 事件（`timeline.csv`） | 256 筆 |
| 讀物 | 175 筆 |
| 概念 | 32 個 |
| 區域報告（`regions/`） | 11 份，包括 `global.md` |
| 分期 | 6 期 |
| 跨國連結（`links.csv`） | 90 條，附 `links-caveats.md` |
| CelesTrak 統計表 | 3 份 |

另外還有 `historiography.md`。

**S5 的論點與組織架構**：
- **統合問題**：天空到底是國家的主權範圍，還是全球公共財？
- **三種對天空的作為**：
  - 穿越與佔用（`passage`）；
  - 從上方觀看與傳輸（`observation`）；
  - 改造天空本身（`modification`）。
- 每筆事件的 `issue` 第一個標籤，就是這三個值之一。

S5 和其他主題不同的地方：

1. **論點視圖的分組不用你擬**：三種作為直接用 `issue` 的第一個標籤分組，對應是確定的，不需要使用者再確認。
2. **有三份統計表**：
   - 每年發射的酬載：依國家分組，另列大型衛星群，例如 Starlink；
   - 各擁有者的在軌物體；
   - 反衛星試射與碰撞產生的碎片數。
   - S5 沒有 `data/sources-stats.md`，來源、下載日期、定義和限制都寫在 `data/README.md` 的「三份統計表」一節。
3. **不做事件內的推導**：S5 的多國事件，外部行動者多半是攔截國、出口國、發射國或衛星業者母國，不是負擔轉嫁的加害方，所以照 S3、S4 不推導。

## 2. 開工前先讀

1. `topics/S5-sky-governance/STATUS.md`：每一輪的「要交給誰」，特別是第三輪。
2. `topics/S5-sky-governance/overview.md`：統合問題、三種作為、六期分期。
3. `topics/S5-sky-governance/data/README.md`：分期分布、`issue` 的用法、三份統計表、「給 SZ 的說明」。
4. `topics/S5-sky-governance/data/links-caveats.md`。

## 3. 範圍

**要做：**

1. **基本設定**：S5 照預設的主題頁顯示，包括時間軸、地圖、讀物、概念、文件、區域報告和史學史。分期色帶要顯示六期。
2. **論點視圖「三種作為」**：
   - 用 `issueGroups` 把 `passage`、`observation`、`modification` 對應到三種作為；
   - 呈現三種作為各自在哪些時期、哪些區域出現；
   - 頁首放一句論點，照 overview 的意思寫。
3. **統計圖**：用 `stats` 畫三份統計表，可以參考 S5 的建議：
   - 每年發射數：堆疊長條，Starlink 另外標出；
   - 各國在軌物體：前十名；
   - 碎片事件：長條圖。
   - 圖下方的來源、說明照 `data/README.md` 寫。
   - **CelesTrak 的使用授權**如果查不到，照實寫「待查證」，不要自己推定。
4. **跨國連結**：
   - 「跨國連結」分頁應該會自動出現。確認 90 條都沒有錯誤，使用限制有顯示；
   - 寫 `networkNote`，內容取自 S5 的 `STATUS.md` 第三輪；
   - **確認一個同國判斷的邊界案例**：S5-T200（UNEA-6）是 Global 事件，但 `country` 寫了會議地點肯亞，和 S5-T193 相同。照規則，一端是 Global 就算跨國，確認網站沒有把 T193 → T200 判成同國。
5. **首頁**：S5 的主題卡要正常顯示統計數字。

**不做：**
- 不修改 `topics/` 底下的任何檔案。資料有問題時，寫在 `site/STATUS.md`，由使用者轉告 S5。
- 不做事件內的推導。

## 4. 完成長什麼樣

- `npm run build` 在乾淨環境可以成功執行。S5 沒有結構性錯誤，格式警告都已記在 `data-report.md`。
- S5 主題頁可以正常運作：論點視圖「三種作為」、三張統計圖、跨國連結分頁。
- S1–S4 的頁面功能和更新前一樣。
- `site/README.md` 已加上 S5 的設定範例。
- 已在本機預覽中檢查淺色模式、深色模式和手機寬度，瀏覽器 console 沒有錯誤。
- 已推到 `main`。使用者確認 Render 部署成功後，這項才算完成。

## 5. 寫在哪裡

只寫 `site/`。需要修改共用檔的地方，回報給 S0。

## 6. 規則

- **git 範圍**：這次 commit 以下內容：
  - `site/`
  - `topics/S5-sky-governance/`；
  - 目前已修改或新增的共用檔：
    - `CLAUDE.md`
    - `REGISTRY.md`
    - `狀態摘要.md`
    - `link-typology.md`
    - `link-typology-revisions.md`
    - `meta-S0_handoff.md`
    - `prompts/`
  - S1、S4 的 `STATUS.md` 有尚未 commit 的修改，可以一起 commit。
- **S6 的資料夾**：S6 可能還在進行中，先問使用者要不要 commit。
- **commit 前**：用 `git status` 確認沒有 `.html` 暫存檔被加入。S5 的資料夾裡有一個 `t.html`。
- **push 前先取得同意**：列出這次要 commit 的檔案清單和摘要，等使用者在對話中同意後才 push。

## 7. 回報

更新 `site/STATUS.md`。內容依序寫：

1. 做了什麼
2. 怎麼確認是對的：寫出可以重做的檢查
3. 結論
4. 未解問題
5. 要交給誰，或需要使用者決定的事：包括要轉告 S5 的資料問題

## 8. 時間估計

- **你的工作**：一輪。
- **使用者**：同意 push 約 5 分鐘；部署後看 S5 頁面約 30 分鐘。
