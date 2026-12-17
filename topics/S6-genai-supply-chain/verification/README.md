# S6 查證腳本與工作紀錄

2026-12-17 依使用者指示，從工作用的暫存資料夾複製到這裡保存。內容是 S6 各輪蒐集與查證的中間產物，供重做查證或追查某筆資料怎麼來的；網站不需要讀取這個資料夾。

**沒有搬入的**：查證時抓下的網頁與 PDF 全文（約 1,300 個網頁快取，以及各輪下載的報告 PDF）。這些有版權，依專案規定只存書目、摘要與連結，不放進專案。

## 資料夾

| 資料夾 | 內容 |
|---|---|
| `scripts/` | 腳本。`validate.py`（timeline 格式檢查）、`urlcheck.py`（網址檢查）、`merge.py`（合併各組事件）、`fetchall.py`、`extract.py`（抓全文、轉文字）、`match.py`、`ovcheck.py`（比對數字是否出現在原文）、`g*_build.py`、`r*_build.py`（各組產生事件的腳本）、`write_v*.py`、`v4*_write.py`（套用查證修正）、`lk_*.py`（連結）、`concepts_draft.py`（概念表草稿）。子資料夾是子代理的工作腳本（`papers_work/`、`books/` 為讀物核對，`v4tools/` 為第二輪 overview 核對） |
| `specs/` | 交給子代理的規格：第一輪蒐集（`S6_spec.md`）、第二輪查證（`verify_spec.md`）、第三輪補地理缺口（`S6_region_spec.md`）、跨國連結（`link_spec.md`）、讀物（`readings_spec.md`） |
| `round1_groups/` | 第一輪四組的事件、overview 段落、媒體清單與筆記；`idmap.json` 是各組原始編號對應到 S6-T 編號 |
| `round2_verify/` | 第二輪查證：待查清單（`v*_queue.md`）、逐筆判定（`v*_verdicts.jsonl`）、overview 數字核對（`v4*_overview.jsonl`、`ov_*`）、自動比對結果（`match_result.json`）、網址清單 |
| `round3_regions/` | 第三輪補地理缺口四組的事件、overview 補充句與筆記（含被擋來源與沒收的線索）；`idmap_regions.json` 是編號對應 |
| `round5_concepts/` | 概念起源書目的逐項核對紀錄 |
| `round6_links_regions/` | 跨國連結的候選、兩組標記結果與不收清單（含理由）；區域報告的輸入（`regions_in/`）與草稿（`regions_draft/`） |
| `round7_readings/` | 讀物兩組的原始清單與逐筆核對紀錄、需人工核對清單；`url_lists/` 是核對用的網址與查詢清單 |
| `status_drafts/` | 寫進 `STATUS.md`、`data/README.md` 前的草稿 |
| `before/` | 修改前的舊版本：`timeline_before_verify.csv`、`overview_before_verify.md`（第二輪查證前）、`timeline_before_regions.csv`、`overview_before_regions.md`（第三輪補地理缺口前） |

## 注意

- 腳本裡的路徑多半寫死成原本暫存資料夾的位置，要重跑需要改路徑。
- 需要全文的比對（`fetchall.py` → `extract.py` → `match.py`）要先重新抓取網頁；部分網站會擋自動請求，結果可能和當時不同。
- 各輪做了什麼、結論是什麼，以 `../STATUS.md` 為準。
