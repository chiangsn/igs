"""從 CelesTrak SATCAT 產生 S5 的三份統計表。

用法：python -I satcat_summary.py <satcat.csv> <sources.html> <輸出資料夾> <資料日期 YYYY-MM-DD>

來源：
  https://celestrak.org/pub/satcat.csv      （衛星目錄，資料同 Space-Track 公開目錄）
  https://celestrak.org/satcat/sources.php  （擁有者代碼對照）

「在軌」的定義：沒有 DECAY_DATE、ORBIT_CENTER 為 EA（環繞地球）。
擁有者（OWNER）是 CelesTrak 的登記擁有者代碼，CIS 代表蘇聯與俄羅斯。
"""
import collections
import csv
import html
import re
import sys

satcat, sources, outdir, asof = sys.argv[1:5]
rows = list(csv.DictReader(open(satcat, encoding="utf-8")))

# 擁有者代碼對照
t = open(sources, encoding="utf-8").read()
names = {}
for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
    cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
             for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)]
    cells = [c for c in cells if c]
    if len(cells) >= 2 and cells[0] != "Source Code":
        names[cells[0]] = cells[-1]


def on_orbit(r):
    return not r["DECAY_DATE"] and r["ORBIT_CENTER"] == "EA"


# 1. 各擁有者的在軌物體
agg = collections.defaultdict(collections.Counter)
for r in rows:
    o = r["OWNER"]
    if r["OBJECT_TYPE"] == "PAY":
        agg[o]["payloads_total"] += 1
    if on_orbit(r):
        agg[o][{"PAY": "payloads_on_orbit", "R/B": "rocket_bodies_on_orbit",
                "DEB": "debris_on_orbit"}.get(r["OBJECT_TYPE"], "unknown_on_orbit")] += 1
        agg[o]["total_on_orbit"] += 1
cols = ["payloads_total", "payloads_on_orbit", "rocket_bodies_on_orbit",
        "debris_on_orbit", "unknown_on_orbit", "total_on_orbit"]
with open(f"{outdir}/space-objects-by-owner.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["owner_code", "owner_name"] + cols + ["as_of"])
    for o, c in sorted(agg.items(), key=lambda kv: -kv[1]["total_on_orbit"]):
        w.writerow([o, names.get(o, "")] + [c[k] for k in cols] + [asof])

# 2. 每年發射的酬載，依擁有者分組，另列大型星系
group = {"US": "united_states", "CIS": "soviet_union_russia", "PRC": "china",
         "JPN": "japan", "IND": "india", "ESA": "europe", "FR": "europe",
         "GER": "europe", "UK": "europe", "IT": "europe", "EUME": "europe",
         "EUTE": "europe", "SPN": "europe"}
mega = {"STARLINK": "starlink", "ONEWEB": "oneweb", "KUIPER": "kuiper",
        "QIANFAN": "qianfan", "HULIANWANG": "guowang"}
gcols = ["united_states", "soviet_union_russia", "china", "europe", "japan",
         "india", "others"]
mcols = list(dict.fromkeys(mega.values()))
yr = collections.defaultdict(collections.Counter)
for r in rows:
    if r["OBJECT_TYPE"] != "PAY" or not r["LAUNCH_DATE"]:
        continue
    y = r["LAUNCH_DATE"][:4]
    yr[y][group.get(r["OWNER"], "others")] += 1
    yr[y]["total"] += 1
    first = r["OBJECT_NAME"].split()[0].split("-")[0]
    if first in mega:
        yr[y][mega[first]] += 1
with open(f"{outdir}/payloads-by-year.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["year"] + gcols + ["total"] + mcols)
    for y in sorted(yr):
        w.writerow([y] + [yr[y][k] for k in gcols + ["total"] + mcols])

# 3. 主要碎片事件（反衛星試射與碰撞）
events = [
    ("1985 美國 ASM-135 擊毀 Solwind P78-1", "ASAT test", "United States", "1985-09-13", "SOLWIND DEB"),
    ("俄羅斯擊毀 Kosmos 1408（1982 年發射的失效衛星）", "ASAT test", "Russia", "2021-11-15", "COSMOS 1408 DEB"),
    ("中國擊毀風雲一號 C", "ASAT test", "China", "2007-01-11", "FENGYUN 1C DEB"),
    ("美國 Burnt Frost 擊毀 USA 193", "ASAT test", "United States", "2008-02-21", "USA 193 DEB"),
    ("Iridium 33 與 Kosmos 2251 碰撞（Iridium 33 碎片）", "collision", "United States; Russia", "2009-02-10", "IRIDIUM 33 DEB"),
    ("Iridium 33 與 Kosmos 2251 碰撞（Kosmos 2251 碎片）", "collision", "Russia; United States", "2009-02-10", "COSMOS 2251 DEB"),
    ("印度 Mission Shakti 擊毀 Microsat-R", "ASAT test", "India", "2019-03-27", "MICROSAT-R DEB"),
]
with open(f"{outdir}/debris-events.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["event_zh", "kind", "country", "event_date", "satcat_name",
                "debris_cataloged", "debris_on_orbit", "as_of"])
    for name, kind, ctry, date, key in events:
        d = [r for r in rows if r["OBJECT_NAME"].startswith(key)]
        w.writerow([name, kind, ctry, date, key, len(d),
                    sum(on_orbit(r) for r in d), asof])
print("ok", len(rows), "objects;", len(agg), "owners;", len(names), "owner names")
