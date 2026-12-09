"""Build a sample seo_data.json (fake numbers) so the dashboard can be previewed without GSC access."""
import json, math, random
from datetime import date, timedelta
from pathlib import Path

random.seed(7)
ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
end = date(2026, 12, 6)
D = lambda n: str(end - timedelta(days=n))
trend = 480
daily = []
for i in range(trend - 1, -1, -1):
    base = 90 + 40 * math.sin(i / 40) + (trend - i) * 0.08
    imp = base * 38 * random.uniform(.85, 1.15)
    daily.append([D(i), round(base * random.uniform(.8, 1.2)), round(imp), round(random.uniform(8, 11), 2)])
langs = {"zh": (2840, 120000, 380), "en": (287, 35704, 160), "ja": (253, 29793, 150), "ko": (117, 15936, 140), "zh-hant": (199, 9000, 60)}
lang = {k: {"clicks": c, "imp": i, "pages": p, "prev_clicks": round(c * random.uniform(.8, 1.1)), "prev_imp": round(i * .95),
            "types": {"blog": [round(c*.6), round(i*.7), 110], "product": [round(c*.2), round(i*.15), 60], "category": [round(c*.1), round(i*.08), 20], "page": [round(c*.05), round(i*.05), 30], "home": [round(c*.05), round(i*.02), 1]}} for k, (c, i, p) in langs.items()}
blog = {k: {"clicks": round(v["clicks"] * .9), "imp": round(v["imp"] * .92), "pages": 118 if k in ("en", "ja") else 117} for k, v in lang.items()}
slugs = ["jingsyuan", "oriental-beauty", "tea-type", "tea-caffeine", "ruby-brew", "black-tea-type", "teathing", "cover-cup", "origin-of-tea", "tea-drunk", "tea-cultivar", "dbl-tea", "lishan-tea", "cold-brew-tea", "si-ji-chun-tea", "tieguanyin", "baojhong-tea"]
pages = []
for lg in langs:
    pre = "" if lg == "zh" else f"/{lg}"
    for s in slugs:
        imp = random.randint(100, 4000); clk = round(imp * random.uniform(.005, .05)); pos = round(random.uniform(2, 15), 2)
        pages.append([f"{pre}/blog/posts/{s}", lg, clk, imp, pos, round(clk * random.uniform(.7, 1.2)), round(pos + random.uniform(-2, 2), 2)])
pages.append(["/categories/oriental-beauty", "zh", 40, 2100, 9.0, 33, 9.8])
pages.append(["/pages/alpine-tea", "zh", 55, 1800, 7.2, 30, 8.4])
pages.sort(key=lambda x: -x[3])
qs = {"en": ["oolong tea", "ceylon tea", "jin xuan tea", "玄米 高", "喝茶禮儀", "oriental beauty tea", "taiwan tea", "tieguanyin"],
      "ja": ["烏龍茶 カフェイン", "知覧茶", "東方美人茶", "台湾茶 おすすめ", "金萱茶", "喝茶禮儀"],
      "ko": ["우롱차", "대만 차", "동방미인", "玄米茶 功效", "철관음"],
      "zh": ["金萱茶", "金萱", "東方美人", "冷泡茶", "鐵觀音", "四季春", "梨山茶", "紅玉紅茶", "包種茶"],
      "zh-hant": ["金萱是什麼茶", "東方美人茶由來"]}
queries = {lg: sorted([[q, random.randint(0, 40), random.randint(10, 1200), round(random.uniform(1, 20), 2)] for q in v], key=lambda x: -x[1]) for lg, v in qs.items()}
tracked = []
for kw in CFG["tracked_keywords"]:
    b = kw["baseline"] or random.uniform(5, 20)
    dd = []
    for i in range(120, -1, -1):
        if random.random() < .85:
            drift = -1.5 if i < 4 and kw["q"].startswith("金萱") else (2.5 if kw["q"] == "梨山茶" and i < 7 else 0)
            dd.append([D(i), random.randint(0, 3), random.randint(5, 60), round(max(1, b + drift + random.uniform(-1.2, 1.2)), 2)])
    pg = [["/blog/posts/x", 3, 300, round(b, 1)]]
    if kw["q"] in ("東方美人", "金萱", "梨山茶"):
        pg = [["/categories/oriental-beauty" if "東方" in kw["q"] else "/blog/posts/jingsyuan", 6, 830, 9.0], ["/blog/posts/oriental-beauty" if "東方" in kw["q"] else "/pages/jingsyuan", 1, 300, 6.3]]
    tracked.append({"q": kw["q"], "baseline": kw["baseline"], "daily": dd, "pages": pg})
changes = []
for ch in CFG["changes"]:
    dd = [[D(i), random.randint(0, 10), random.randint(40, 300), round(random.uniform(4, 12), 2)] for i in range(56, -1, -1)]
    changes.append({**ch, "daily": dd, "top_queries": [["示範搜尋詞", 2, 120, 6.4]]})
blog = {}
ixu = {}
for sl in slugs:
    b = {"langs": {}, "queries": {}, "in_sitemap": True}
    for lg in ("zh", "en", "ja", "ko", "zh-hant"):
        if random.random() < .9:
            imp = random.randint(0, 3000); b["langs"][lg] = [round(imp * random.uniform(0, .05)), imp, round(random.uniform(2, 20), 2), random.randint(0, 50), round(random.uniform(2, 20), 2)]
        b["queries"][lg] = [["示範搜尋詞 " + lg, 3, 120, 5.5], ["另一個詞", 1, 80, 8.1]]
        pre = "" if lg == "zh" else f"/{lg}"
        if lg != "zh-hant":
            v = random.choice(["PASS", "PASS", "PASS", "NEUTRAL"])
            ixu[f"https://www.jsy-tea.com{pre}/blog/posts/{sl}"] = {"verdict": v, "coverage": "已提交並建立索引" if v == "PASS" else "已檢索 - 目前未建立索引", "last_crawl": "2026-12-01", "google_canonical": f"https://www.jsy-tea.com{pre}/blog/posts/{sl}" if random.random() < .9 else f"https://www.jsy-tea.com/blog/posts/{sl}", "user_canonical": f"https://www.jsy-tea.com{pre}/blog/posts/{sl}", "checked": "2026-12-09"}
    blog[sl] = b
sitemap = {lg: {"total": 790, "types": {"blog": 120, "product": 400, "category": 160, "page": 100, "home": 1}} for lg in ("zh", "en", "ja", "ko", "zh-hant")}
(ROOT / "site" / "data").mkdir(parents=True, exist_ok=True)
(ROOT / "site" / "data" / "index_status.json").write_text(json.dumps({"titles": {s: "示範文章：" + s for s in slugs}, "urls": ixu, "updated": "2026-12-09"}, ensure_ascii=False), encoding="utf-8")
chs = ["Organic Search", "Direct", "Paid Search", "Organic Social", "Referral", "Cross-network", "Email"]
m = lambda k: [k*1.0, k*0.8, k*0.6, round(k*random.uniform(.005, .03)), round(k*random.uniform(.005, .03))*1200]
ga4 = {"channels": [[c, rg] + m(random.randint(300, 5000)) for c in chs for rg in ("cur", "prev")],
       "ai_sources": [[src, rg] + m(random.randint(5, 120)) for src in ("chatgpt.com", "perplexity.ai", "gemini.google.com") for rg in ("cur", "prev")],
       "daily_channel": [[D(i).replace("-", ""), c] + m(random.randint(50, 200)) for i in range(200) for c in ("Organic Search", "Direct")],
       "daily_ai": [[D(i).replace("-", "")] + m(random.randint(0, 8)) for i in range(200)],
       "landing_organic": [[f"/blog/posts/{sl}"] + m(random.randint(20, 900)) for sl in slugs],
       "landing_ai": [[f"/blog/posts/{sl}"] + m(random.randint(1, 40)) for sl in slugs[:6]],
       "device_channel": [[d, "Organic Search"] + m(random.randint(100, 3000)) for d in ("mobile", "desktop", "tablet")]}
out = {"ga4": ga4, "gsc_device": [["MOBILE", 4000, 250000, 7.1], ["DESKTOP", 2200, 120000, 6.2], ["TABLET", 80, 6000, 8.0]],
       "gsc_country": [["twn", 6000, 300000, 6.5], ["hkg", 300, 30000, 8.0], ["usa", 120, 20000, 12.1]], "blog": blog, "sitemap": sitemap, "meta": {"site": "sc-domain:jsy-tea.com（示範資料）", "generated_at": "2026-12-09T06:17", "end": str(end), "cur": [D(27), str(end)], "prev": [D(55), D(28)],
                "trend_start": D(trend - 1), "baseline_label": CFG["baseline_label"], "alert_drop_threshold": 2},
       "daily": daily, "pages": pages, "lang": lang, "blog_lang": blog, "queries": queries, "tracked": tracked, "changes": changes}
(ROOT / "site" / "data").mkdir(parents=True, exist_ok=True)
(ROOT / "site" / "data" / "seo_data.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print("sample written")
