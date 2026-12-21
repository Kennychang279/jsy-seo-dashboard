"""On-demand Search Console query (read-only), used when the Search Console MCP quota is used up.
Env: PAGE (path or full URL, optional), QUERY_REGEX (optional), DIMS (comma separated), DAYS, ROWS.
Compares the last DAYS days with the DAYS before. Writes data/gsc_query.json (uploaded as an artifact, not committed)."""
import json, os
from datetime import date, timedelta
import fetch_gsc as g

g.SESSION = g.get_session()
page = os.environ.get("PAGE", "").strip()
rx = os.environ.get("QUERY_REGEX", "").strip()
dims = [d.strip() for d in (os.environ.get("DIMS") or "query").split(",") if d.strip()]
days, top = int(os.environ.get("DAYS") or 28), int(os.environ.get("ROWS") or 40)
f = []
if page:
    f.append({"dimension": "page", "operator": "equals",
              "expression": page if page.startswith("http") else g.CONFIG["site_origin"] + page})
if rx:
    f.append({"dimension": "query", "operator": "includingRegex", "expression": rx})
end = date.today() - timedelta(days=2)
s1 = end - timedelta(days=days - 1)
e0 = s1 - timedelta(days=1)
s0 = e0 - timedelta(days=days - 1)

def pull(a, b, d):
    return {tuple(r.get("keys", [])): r for r in g.query(a, b, d, f)}

def fmt(r):
    return {"clicks": r["clicks"], "imp": r["impressions"], "pos": round(r["position"], 2)} if r else {"clicks": 0, "imp": 0, "pos": None}

def table(d):
    c, p = pull(s1, end, d), pull(s0, e0, d)
    rows = [{"keys": list(k), "cur": fmt(c.get(k)), "prev": fmt(p.get(k))} for k in set(c) | set(p)]
    rows.sort(key=lambda r: -max(r["cur"]["imp"], r["prev"]["imp"]) - 1000 * max(r["cur"]["clicks"], r["prev"]["clicks"]))
    return rows

out = {"page": page, "query_regex": rx, "dims": dims, "cur": [str(s1), str(end)], "prev": [str(s0), str(e0)],
       "total": table([]), "rows": table(dims)[:top]}
with open(g.ROOT / "data" / "gsc_query.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print("rows", len(out["rows"]))
