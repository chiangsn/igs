# 後續任務：SZ — 把 S7（外部課程大綱盤點）加進視覺化網站

> 建立：2026-12-19（S0 撰寫）
> 開場：使用者在既有的 SZ session 貼上「下一個任務：請讀 `prompts/SZ-S7-visualization.md`」。

## 1. 這個任務是什麼

S7 盤點了其他學校、教科書、學會的 Introduction to Global Studies 導論課，看它們怎麼組織一學期。S7 兩輪已經完成，使用者要把成果放上網站。

S7 和 S1–S6 不同，**不是主題資料**：
- 資料夾在 `syllabi/S7-external/`，不在 `topics/`，目前網站 build 不會讀到；
- 沒有 `timeline.csv`、`links.csv`，主體是一門課一列的課程清單。

所以這次要為課程大綱另做一種頁面，不套用主題頁。

S7 的資料：

| 檔案 | 內容 |
|---|---|
| `syllabi-catalog.csv` | 57 門課，一門一列。大學部 48、研究所 9（`notes` 開頭為 `[研究所]`） |
| `readings.csv` | 12 本教科書與讀本，欄位同主題的 `readings.csv` |
| `structures.md` | 9 種課程結構類型（A–I）的定義、優缺點、實例；常見單元的頻率與位置 |
| `overview.md` | 總結：有哪些做法、評量、地區差異、台灣、S1–S6 主題在外部課程中的位置、教科書、學會、缺口 |
| `scripts/unit_stats.py` | 把 `units` 欄的單元用關鍵字編進 20 個類別，算出現頻率和第一次出現的位置 |

`syllabi-catalog.csv` 的欄位：

```
id,institution,country,region,course_title,program,year,language,structure_type,units,textbooks,assessment,url,access,source,notes
```

- `structure_type`：A–I，或「待查證」（1 筆）；
- `units`：各週或各單元的主題，依順序以 `;` 分隔；
- `region`：用 `CLAUDE.md` 的區域清單。

## 2. 開工前先讀

1. `syllabi/S7-external/STATUS.md`：特別是第 2 節（檢查方法）、第 3 節（結論）、第 5 節。
2. `syllabi/S7-external/structures.md`。
3. `syllabi/S7-external/overview.md`。
4. `syllabi/S7-external/scripts/unit_stats.py` 開頭的說明。

## 3. 範圍

**要做：**

1. **讀進 S7 的資料**：build 時讀 `syllabi/S7-external/`。S7 的格式警告另外記在 `data-report.md`，不套用主題的驗證規則，例如不要求分期、時間軸。
2. **新增一個「課程大綱」頁**，從首頁和導覽列都能進入，和主題卡分開放。頁面內容：
   - **課程清單**：57 門課，可以依地區、結構類型、大學部或研究所篩選。點開一門課，顯示依順序排列的單元、教科書、評量、原始網址。
   - **結構類型**：9 種類型各有幾門課，大學部和研究所分開，並附 `structures.md` 的定義和實例。
   - **常見單元**：各類別的出現比例，以及第一次出現的平均位置（0 是第一個單元，1 是最後一個）。
     - 可以用一張圖同時呈現頻率和位置，例如橫軸是位置、點的大小是頻率。
     - 數字要和 `structures.md` 第三節的表一致。
     - 計算方式照 `unit_stats.py` 的規則，可以在 build 時移植成網站的程式，或執行這支腳本取用輸出。不論哪一種，都要比對 `structures.md` 的數字。
   - **文件**：`overview.md`、`structures.md` 照現有的文件頁方式顯示。
   - **讀物**：12 本教科書照現有的讀物表顯示。
3. **頁首說明**：寫明這是外部課程的盤點，不是本院的課程設計；關鍵字編碼是粗略的，只看趨勢。理由取自 `structures.md` 第四節。

**不做：**
- 不修改 `syllabi/` 底下的任何檔案。資料有問題時，寫在 `site/STATUS.md`，由使用者轉告 S7。
- 不讀 `syllabi/collected/`，那是使用者的原始資料。
- 不把 S7 的課程和 S1–S6 的事件做連結。

## 4. 完成長什麼樣

- `npm run build` 在乾淨環境可以成功執行。S7 的格式警告都已記在 `data-report.md`。
- 「課程大綱」頁可以正常運作：課程清單的篩選、結構類型、常見單元的圖、文件、讀物。
- 常見單元的數字和 `structures.md` 一致；不一致的地方寫在 `site/STATUS.md`。
- S1–S6 的頁面功能和更新前一樣。
- `site/README.md` 已寫明課程大綱頁讀哪些檔案、怎麼計算。
- 已在本機預覽中檢查淺色模式、深色模式和手機寬度，瀏覽器 console 沒有錯誤。
- 已推到 `main`。使用者確認 Render 部署成功後，這項才算完成。

## 5. 寫在哪裡

只寫 `site/`。需要修改共用檔的地方，回報給 S0。

## 6. 規則

- **git 範圍**：這次 commit 以下內容：
  - `site/`
  - `syllabi/S7-external/`（包括 `archive/r1/` 和 `scripts/`）
  - 目前已修改或新增的共用檔：`REGISTRY.md`、`狀態摘要.md`、`prompts/`
- **commit 前**：用 `git status` 確認沒有 `.html` 暫存檔或下載的大綱原檔被加入。
- **push 前先取得同意**：列出這次要 commit 的檔案清單和摘要，等使用者在對話中同意後才 push。

## 7. 回報

更新 `site/STATUS.md`。內容依序寫：

1. 做了什麼
2. 怎麼確認是對的：寫出可以重做的檢查，包括和 `structures.md` 數字的比對
3. 結論
4. 未解問題
5. 要交給誰，或需要使用者決定的事：包括要轉告 S7 的資料問題

## 8. 時間估計

- **你的工作**：一輪。
- **使用者**：同意 push 約 5 分鐘；部署後看課程大綱頁約 30 分鐘。
