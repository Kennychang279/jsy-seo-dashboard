"""One-off: why Chinese organic traffic is down. Prints tables to the job log."""
import os, sys, json
from datetime import date, timedelta
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
import fetch_gsc as g

FOREIGN = r"jsy-tea\.com/(en|ja|ko|th|id|de|fr|zh-hant)(/|$)"
MAIN = [{"dimension": "page", "operator": "excludingRegex", "expression": FOREIGN}]
DUP = [{"dimension": "page", "operator": "includingRegex", "expression": r"jsy-tea\.com/zh-hant(/|$)"}]
ZHALL = [{"dimension": "page", "operator": "excludingRegex", "expression": r"jsy-tea\.com/(en|ja|ko|th|id|de|fr)(/|$)"}]
end = date.today() - timedelta(days=3)
q = lambda s, e, d, f=None: g.query(s, e, d, f)

def strip(u):
    p = u.replace("https://www.jsy-tea.com", "")
    return p[8:] if p.startswith("/zh-hant/") else ("/" if p == "/zh-hant" else p)

def monthly(name, f):
    rows = q(end - timedelta(days=479), end, ["date"], f)
    m = defaultdict(lambda: [0, 0, 0.0])
    for r in rows:
        k = r["keys"][0][:7]; m[k][0] += r["clicks"]; m[k][1] += r["impressions"]; m[k][2] += r["position"] * r["impressions"]
    print(f"\n## {name} monthly: month clicks imp ctr pos")
    for k in sorted(m):
        c, i, p = m[k]; print(k, int(c), int(i), f"{c/i*100:.2f}%" if i else "-", f"{p/i:.1f}" if i else "-")
    w = defaultdict(lambda: [0, 0, 0.0])
    for r in rows:
        d = date.fromisoformat(r["keys"][0])
        if d < end - timedelta(days=139): continue
        k = str(d - timedelta(days=d.weekday())); w[k][0] += r["clicks"]; w[k][1] += r["impressions"]; w[k][2] += r["position"] * r["impressions"]
    print(f"## {name} weekly (Mon): clicks imp ctr pos")
    for k in sorted(w):
        c, i, p = w[k]; print(k, int(c), int(i), f"{c/i*100:.2f}%" if i else "-", f"{p/i:.1f}" if i else "-")

g.SESSION = g.get_session()
monthly("ZH MAIN", MAIN)
monthly("ZH-HANT DUP", DUP)

cs, ce = end - timedelta(days=27), end
ys, ye = cs - timedelta(days=364), ce - timedelta(days=364)
ps, pe = cs - timedelta(days=28), cs - timedelta(days=1)

def pagemap(s, e):
    m = defaultdict(lambda: [0, 0, 0.0])
    for r in q(s, e, ["page"], ZHALL):
        k = strip(r["keys"][0]); m[k][0] += r["clicks"]; m[k][1] += r["impressions"]; m[k][2] += r["position"] * r["impressions"]
    return m
C, Y, P = pagemap(cs, ce), pagemap(ys, ye), pagemap(ps, pe)
def fmt(v): return f"{int(v[0])}c/{int(v[1])}i/p{v[2]/v[1]:.1f}" if v[1] else "-"
print(f"\n## pages (zh main+dup merged) cur {cs}..{ce} vs lastyear {ys}..{ye} vs prev {ps}..{pe}; sorted by click loss vs last year")
keys = set(C) | set(Y)
rows = sorted(keys, key=lambda k: C[k][0] - Y[k][0])
for k in rows[:40]:
    print(k, "| cur", fmt(C[k]), "| ly", fmt(Y[k]), "| prev", fmt(P[k]), "| Δly", int(C[k][0] - Y[k][0]))
print("\n## biggest gainers vs last year")
for k in rows[-12:]:
    print(k, "| cur", fmt(C[k]), "| ly", fmt(Y[k]), "| Δly", int(C[k][0] - Y[k][0]))
tot = lambda M: [sum(v[0] for v in M.values()), sum(v[1] for v in M.values())]
print("TOTAL cur", tot(C), "ly", tot(Y), "prev", tot(P))

def qmap(s, e):
    m = defaultdict(lambda: [0, 0, 0.0])
    for r in q(s, e, ["query"], ZHALL):
        k = r["keys"][0]; m[k][0] += r["clicks"]; m[k][1] += r["impressions"]; m[k][2] += r["position"] * r["impressions"]
    return m
QC, QY = qmap(cs, ce), qmap(ys, ye)
print("\n## queries losing most clicks vs last year")
for k in sorted(set(QC) | set(QY), key=lambda k: QC[k][0] - QY[k][0])[:40]:
    print(k, "| cur", fmt(QC[k]), "| ly", fmt(QY[k]))

print("\n## target queries: page split (28d)")
for kw in ["普洱茶", "白茶", "紅茶", "茶包", "茶葉禮盒", "茶葉", "普洱", "紫砂壺", "香片", "白茶功效", "茶葉保存期限", "普洱茶怎麼泡", "茶的種類", "京盛宇"]:
    rs = q(cs, ce, ["page"], [{"dimension": "query", "operator": "equals", "expression": kw}])
    rs.sort(key=lambda r: -r["impressions"])
    print(kw, " || ".join(f"{r['keys'][0].replace('https://www.jsy-tea.com','')} {int(r['clicks'])}c/{int(r['impressions'])}i/p{r['position']:.1f}" for r in rs[:4]))

print("\n## device zh main cur vs ly")
for s, e in ((cs, ce), (ys, ye)):
    print(s, [(r["keys"][0], int(r["clicks"]), int(r["impressions"]), round(r["position"], 1)) for r in q(s, e, ["device"], ZHALL)])
print("\n## searchAppearance zh cur vs ly")
for s, e in ((cs, ce), (ys, ye)):
    print(s, [(r["keys"][0], int(r["clicks"]), int(r["impressions"])) for r in q(s, e, ["searchAppearance"], ZHALL)])

print("\n## HOMEPAGE daily (/ and /zh-hant)")
HP = [{"dimension": "page", "operator": "includingRegex", "expression": r"^https://www\.jsy-tea\.com/(zh-hant/?)?$"}]
for r in q(date(2026, 11, 1), end, ["date"], HP):
    print(r["keys"][0], int(r["clicks"]), int(r["impressions"]), f"{r['ctr']*100:.1f}%", f"{r['position']:.1f}")
def hq(s, e):
    m = {}
    for r in q(s, e, ["query"], HP):
        m[r["keys"][0]] = (r["clicks"], r["impressions"], r["position"])
    return m
B, A = hq(date(2026, 11, 20), date(2026, 12, 3)), hq(date(2026, 12, 4), end)
LB, LA = hq(date(2025, 11, 20), date(2025, 12, 3)), hq(date(2025, 12, 4), end - timedelta(days=364))
for nm, M in (("before 11/20-12/3", B), ("after 12/4-", A), ("ly before", LB), ("ly after", LA)):
    tc = sum(v[0] for v in M.values()); ti = sum(v[1] for v in M.values())
    br = sum(v[0] for k, v in M.items() if "京盛宇" in k or "jsy" in k.lower() or "jing" in k.lower())
    print(nm, "clicks", int(tc), "imp", int(ti), "brand clicks", int(br))
print("homepage queries before vs after (top by before clicks)")
for k in sorted(set(B) | set(A), key=lambda k: -(B.get(k, (0,))[0] + A.get(k, (0,))[0]))[:25]:
    b, a = B.get(k, (0, 0, 0)), A.get(k, (0, 0, 0))
    print(k, f"before {int(b[0])}c/{int(b[1])}i/p{b[2]:.1f}", f"after {int(a[0])}c/{int(a[1])}i/p{a[2]:.1f}")
print("\n## brand query trend monthly (京盛宇*)")
rows = q(end - timedelta(days=479), end, ["date"], [{"dimension": "query", "operator": "contains", "expression": "京盛宇"}])
m = defaultdict(lambda: [0, 0])
for r in rows: m[r["keys"][0][:7]][0] += r["clicks"]; m[r["keys"][0][:7]][1] += r["impressions"]
for k in sorted(m): print(k, int(m[k][0]), int(m[k][1]))
