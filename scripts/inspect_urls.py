"""On-demand: read jsy-tea.com sitemaps, inspect URLs changed since SINCE (or listed in EXTRA),
and write data/inspect_report.json + a printed summary. Uses the URL Inspection API (2000/day)."""
import json, os, re, sys, time
from datetime import date
import requests
sys.path.insert(0, os.path.dirname(__file__))
import fetch_gsc as g

SINCE = os.environ.get("SINCE", "2026-11-25")
LIMIT = int(os.environ.get("LIMIT", "400"))
EXTRA = [u.strip() for u in os.environ.get("EXTRA", "").split() if u.strip()]
UA = {"User-Agent": "Mozilla/5.0 (jsy-seo-dashboard)"}

def locs(url, depth=0):
    try:
        x = requests.get(url, headers=UA, timeout=60).text
    except Exception as e:
        print("sitemap fail", url, e); return []
    out = []
    for blk in re.findall(r"<(?:url|sitemap)>(.*?)</(?:url|sitemap)>", x, re.S):
        loc = re.search(r"<loc>\s*(.*?)\s*</loc>", blk, re.S)
        lm = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", blk, re.S)
        if not loc: continue
        u = loc.group(1).replace("&amp;", "&")
        if "<sitemapindex" in x and depth < 2:
            out += locs(u, 1)
        else:
            out.append((u, (lm.group(1)[:10] if lm else None)))
    return out

def main():
    g.SESSION = g.get_session()
    urls = locs("https://www.jsy-tea.com/sitemap.xml")
    print("sample:", urls[:3]); print("sitemap urls:", len(urls), "with lastmod:", sum(1 for _, l in urls if l))
    sm = dict(urls)
    pick = [] if os.environ.get("ONLY_EXTRA") else [u for u, l in urls if l and l >= SINCE]
    pick = list(dict.fromkeys(EXTRA + pick))[:LIMIT]
    print("inspecting:", len(pick))
    res = []; T0 = time.time()
    for i, u in enumerate(pick):
        try:
            r = g.inspect(u)
        except RuntimeError:
            print("QUOTA at", i); break
        except Exception as e:
            r = {"error": str(e)[:120]}
        r.update(url=u, lastmod=sm.get(u), in_sitemap=u in sm)
        lc = r.get("last_crawl")
        r["need"] = ("not_indexed" if r.get("verdict") != "PASS" else
                     "stale" if (r["lastmod"] and lc and lc < r["lastmod"]) else "ok")
        res.append(r)
        if i%25==0: print(i, round(time.time()-T0), "s", flush=True)
    os.makedirs("data", exist_ok=True)
    json.dump({"run": str(date.today()), "since": SINCE, "results": res},
              open("data/inspect_report.json", "w"), ensure_ascii=False, indent=1)
    for k in ("not_indexed", "stale", "ok"):
        print(f"== {k}: {sum(1 for r in res if r['need']==k)}")
    for r in res:
        if r["need"] != "ok":
            print(r["need"], r.get("coverage"), r.get("last_crawl"), r.get("lastmod"), r["url"], "G=" + str(r.get("google_canonical")), "U=" + str(r.get("user_canonical")))

if __name__ == "__main__":
    main()
