"""Daily: build the 'to request indexing' list.
Candidates = config.index.queue + sitemap URLs whose lastmod is within N days (minus skip patterns).
Each is inspected (URL Inspection API) and kept if Google hasn't seen the latest version.
URLs requested in the last 7 days (data/index_log.json) are skipped.
Writes data/index_todo.json (shown on the dashboard, read by the request task)."""
import json, os, re, time
from datetime import date, timedelta, datetime
import inspect_urls as iu
import fetch_gsc as g

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8")).get("index", {})
today = date.today()
DAYS = cfg.get("days", 7); LIMIT = cfg.get("limit", 280); BUDGET = cfg.get("minutes", 32) * 60
skip = [re.compile(p) for p in cfg.get("skip_patterns", [])]
logp = os.path.join(ROOT, "data", "index_log.json")
log = json.load(open(logp)) if os.path.exists(logp) else []
recent = {e["url"] for e in log if e.get("result") == "OK" and e["date"] >= str(today - timedelta(days=7))}
force = {(u if u.startswith("http") else "https://www.jsy-tea.com" + u) for u in cfg.get("force", [])}  # resend even if sent within 7 days
recent -= force
lastreq = {}
for e in log:
    if e.get("result") == "OK": lastreq[e["url"]] = max(lastreq.get(e["url"], ""), e["date"])

def path(u): return u.replace("https://www.jsy-tea.com", "")
def skipped(u): return any(p.search(path(u)) for p in skip)

def main():
    g.SESSION = g.get_session()
    sm = dict(iu.locs("https://www.jsy-tea.com/sitemap.xml"))
    queue = [q if q.startswith("http") else "https://www.jsy-tea.com" + q for q in cfg.get("queue", [])]
    since = str(today - timedelta(days=DAYS))
    fresh = sorted([u for u, l in sm.items() if l and l >= since and l < str(today)], key=lambda u: sm[u], reverse=True)
    def rank(u):
        p = path(u)
        return (0 if re.match(r"^/(pages|blog)/", p) else 1 if re.match(r"^/(products|categories)/", p) else 2)
    fresh.sort(key=rank)
    cands = [u for u in dict.fromkeys(queue + fresh) if u not in recent and not skipped(u)][:LIMIT]
    print("candidates", len(cands))
    todo, seen, T0 = [], 0, time.time()
    for u in cands:
        if time.time() - T0 > BUDGET: print("time budget reached"); break
        try: r = g.inspect(u)
        except RuntimeError: print("API quota"); break
        except Exception as e: print("err", u, e); continue
        seen += 1
        lc, lm, cov = r.get("last_crawl"), sm.get(u), r.get("coverage") or ""
        gc = r.get("google_canonical") or ""
        reason = None
        if r.get("verdict") != "PASS":
            if "替代頁面" in cov or "Alternate" in cov or "/zh-hant/" in gc: reason = None  # platform canonical, not fixable by requesting
            else: reason = "未收錄：" + cov
        elif lm and lc and lc < lm and not (lastreq.get(u) and lc >= lastreq[u]): reason = f"已更新（{lm}）但 Google 上次讀取是 {lc}"
        if u in queue and not reason:
            req = lastreq.get(u, "")
            if not lc or lc < max(req, cfg.get("queue_since", "")): reason = "手動加入的待送網址"
        if reason:
            todo.append({"url": u, "path": path(u), "reason": reason, "last_crawl": lc, "lastmod": lm,
                         "queue": u in queue})
    if seen == 0:
        # 配額用完、一個都沒檢查到：沿用上一份清單中還沒送的，再補上手動加入的待送網址，避免當天清單變空
        prevp = os.path.join(ROOT, "data", "index_todo.json")
        old = json.load(open(prevp)).get("todo", []) if os.path.exists(prevp) else []
        sent = {e["url"] for e in log if e.get("result") == "OK"}
        have = set()
        for t in old:
            if t["url"] not in sent and t["url"] not in recent:
                todo.append(t); have.add(t["url"])
        for u in cands:
            if u in queue and u not in have and u not in lastreq:
                todo.append({"url": u, "path": path(u), "reason": "手動加入的待送網址（今天配額用完，未檢查）",
                             "last_crawl": None, "lastmod": sm.get(u), "queue": True})
        print("quota fallback: carried", len(todo))
    todo.sort(key=lambda t: (not t["queue"], rank(t["url"])))
    out = {"generated": datetime.now(g.TPE).strftime("%Y-%m-%d %H:%M"), "checked": seen, "todo": todo,
           "recent_requests": sorted([e for e in log if e["date"] >= str(today - timedelta(days=14))],
                                     key=lambda e: e["date"], reverse=True)}
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "data", "index_todo.json"), "w"), ensure_ascii=False, indent=1)
    print("todo", len(todo))
    for t in todo[:40]: print(" ", t["path"], t["reason"])

if __name__ == "__main__":
    main()
