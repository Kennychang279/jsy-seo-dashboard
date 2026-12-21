"""Compact daily SEO brief from seo_data.json -> data/seo_brief.json (read by the daily SEO task)."""
import json, sys, os
from datetime import date, timedelta

src, out = sys.argv[1], sys.argv[2]
D = json.load(open(src, encoding="utf-8"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
AL = cfg.get("alert", {})
MAIN = AL.get("main_pages", {})
OK = [set(p) for p in AL.get("cannibal_ok", [])]


def wpos(rows):
    imp = sum(r[2] for r in rows)
    return (round(sum(r[2] * r[3] for r in rows) / imp, 2) if imp else None), imp, sum(r[1] for r in rows)


daily = sorted(D.get("daily", []) + D.get("daily_fresh", []))
last = daily[-1][0] if daily else None
avg_imp = sum(r[2] for r in daily[-15:-1]) / max(1, len(daily[-15:-1]))
if daily and daily[-1][2] < 0.7 * avg_imp:
    daily = daily[:-1]
end = daily[-1][0]
d = lambda s, n: str(date.fromisoformat(s) + timedelta(days=n))
w1 = [r for r in daily if d(end, -6) <= r[0] <= end]
w0 = [r for r in daily if d(end, -13) <= r[0] <= d(end, -7)]
wy = [r for r in daily if d(end, -370) <= r[0] <= d(end, -364)]
tot = lambda rows: {"clicks": sum(r[1] for r in rows), "imp": sum(r[2] for r in rows), "pos": wpos(rows)[0]}
brief = {"generated": D["meta"]["generated_at"], "week_end": end,
         "site_week": {"this": tot(w1), "last": tot(w0), "last_year": tot(wy)}}

kws = []
for t in D.get("tracked", []):
    dd = t["daily"]
    a = [r for r in dd if d(end, -6) <= r[0] <= end]
    b = [r for r in dd if d(end, -13) <= r[0] <= d(end, -7)]
    b4 = [r for r in dd if d(end, -34) <= r[0] <= d(end, -7)]
    pa, ia, ca = wpos(a); pb, ib, cb = wpos(b); p4, i4, _ = wpos(b4)
    pages = sorted(t.get("pages", []), key=lambda r: -r[2])
    timp = sum(p[2] for p in pages) or 1
    top = [{"page": p[0], "clicks": p[1], "imp": p[2], "pos": p[3], "share": round(p[2] / timp, 2)} for p in pages[:5]]
    rivals = [p["page"] for p in top if p["share"] >= AL.get("cannibal_share", 0.25) and p["imp"] >= 20]
    flags = []
    # 對比前 4 週平均，避免單週小量波動誤報
    if pa and p4 and ia >= 30 and pa - p4 >= 1.5: flags.append("dropped")
    if pa and p4 and p4 - pa >= 1.5: flags.append("improved")
    if t.get("baseline") and pa and pa - t["baseline"] >= 2: flags.append("below_baseline")
    if len(rivals) >= 2 and not any(set(rivals) <= ok for ok in OK): flags.append("cannibalization")
    if pa and 4 <= pa <= 15 and ia >= 100: flags.append("striking_distance")
    zh_imp = sum(p[2] for p in t.get("pages", []) if p[0].startswith("/zh-hant/"))
    kws.append({"q": t["q"], "zh_hant_share": round(zh_imp / timp, 2), "baseline": t.get("baseline"), "pos": pa, "pos_last_week": pb, "pos_prev4w": p4, "imp": ia, "clicks": ca,
                "clicks_last_week": cb, "main_page": MAIN.get(t["q"]), "top_pages": top, "flags": flags})
brief["keywords"] = kws

zp = [p for p in D.get("pages", []) if p[1] == "zh-hant"]
brief["zh_hant_duplicates"] = {"clicks_28d": sum(p[2] for p in zp), "imp_28d": sum(p[3] for p in zp),
    "share_of_chinese_clicks": round(sum(p[2] for p in zp) / max(1, sum(p[2] for p in D.get("pages", []) if p[1] in ("zh", "zh-hant"))), 3),
    "top": [{"page": p[0], "clicks": p[2], "imp": p[3], "pos": p[4]} for p in sorted(zp, key=lambda p: -p[3])[:10]]}
brief["languages"] = {k: {kk: v.get(kk) for kk in ("clicks", "prev_clicks", "yoy_clicks", "imp", "prev_imp")} for k, v in D.get("lang", {}).items()}
brief["blog_languages"] = D.get("blog_lang", {})

pages = D.get("pages", [])
dec = sorted([p for p in pages if (p[5] or 0) >= 20], key=lambda p: (p[2] - p[5]))[:12]
brief["pages_losing_clicks"] = [{"page": p[0], "lang": p[1], "clicks": p[2], "prev_clicks": p[5], "pos": p[4], "prev_pos": p[6]} for p in dec]
opp = [q for q in D.get("queries", {}).get("zh", []) if 4 <= q[3] <= 15 and q[2] >= 300]
brief["striking_distance_queries"] = [{"q": q[0], "clicks": q[1], "imp": q[2], "pos": q[3]} for q in sorted(opp, key=lambda q: -q[2])[:20]]

g = D.get("ga4") or {}
def gsum(rows, per):
    o = {}
    for r in rows:
        if r[1] != per: continue
        o[r[0]] = o.get(r[0], 0) + r[2]
    return o
brief["ga4_channels_28d"] = {"cur": gsum(g.get("channels", []), "cur"), "prev": gsum(g.get("channels", []), "prev")}
brief["ai_sources_28d"] = {"cur": gsum(g.get("ai_sources", []), "cur"), "prev": gsum(g.get("ai_sources", []), "prev")}
brief["changes"] = [{"date": c["date"], "path": c["path"], "label": c.get("label"), "note": c.get("note")} for c in D.get("changes", [])]
json.dump(brief, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("brief ok", len(kws), "keywords; week_end", end)
