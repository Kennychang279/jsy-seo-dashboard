"""Pull Google Search Console data for jsy-tea.com and write site/data/seo_data.json.

Runs daily in GitHub Actions. Auth: a Google Cloud service account whose JSON key
is passed in the GSC_SA_KEY environment variable (a GitHub secret). The service
account's email must be added as a user on the Search Console property.
"""
import html
import json
import re
import os
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urlparse

import requests
from google.oauth2 import service_account
from google.oauth2 import credentials as user_credentials
from google.auth.transport.requests import Request

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
OUT = ROOT / "site" / "data" / "seo_data.json"
SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly", "https://www.googleapis.com/auth/analytics.readonly"]
TPE = timezone(timedelta(hours=8))


def get_session():
    """Two ways to sign in (set as GitHub secrets):
    A) GSC_REFRESH_TOKEN + GSC_CLIENT_ID + GSC_CLIENT_SECRET  -> a person's Google account (OAuth)
    B) GSC_SA_KEY                                             -> a service account JSON key
    A is used when its secrets exist; otherwise B.
    """
    rt = os.environ.get("GSC_REFRESH_TOKEN")
    raw = os.environ.get("GSC_SA_KEY")
    if rt:
        cid, csec = os.environ.get("GSC_CLIENT_ID"), os.environ.get("GSC_CLIENT_SECRET")
        if not (cid and csec):
            sys.exit("GSC_REFRESH_TOKEN is set but GSC_CLIENT_ID / GSC_CLIENT_SECRET are missing")
        creds = user_credentials.Credentials(
            token=None, refresh_token=rt, client_id=cid, client_secret=csec,
            token_uri="https://oauth2.googleapis.com/token")
    elif raw:
        creds = service_account.Credentials.from_service_account_info(json.loads(raw), scopes=SCOPES)
    else:
        sys.exit("No credentials: set GSC_REFRESH_TOKEN/GSC_CLIENT_ID/GSC_CLIENT_SECRET or GSC_SA_KEY")
    creds.refresh(Request())
    s = requests.Session()
    s.headers["Authorization"] = f"Bearer {creds.token}"
    return s


SESSION = None
API = "https://searchconsole.googleapis.com/webmasters/v3/sites/{}/searchAnalytics/query"


def query(start, end, dims, filters=None, row_limit=25000, max_rows=100000, data_state="final"):
    url = API.format(quote(CONFIG["site_url"], safe=""))
    rows, start_row = [], 0
    while True:
        body = {
            "startDate": str(start),
            "endDate": str(end),
            "dimensions": dims,
            "rowLimit": row_limit,
            "startRow": start_row,
            "dataState": data_state,
        }
        if filters:
            body["dimensionFilterGroups"] = [{"filters": filters}]
        for attempt in range(5):
            r = SESSION.post(url, json=body, timeout=120)
            if r.status_code in (429, 500, 503):
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            break
        else:
            r.raise_for_status()
        batch = r.json().get("rows", [])
        rows.extend(batch)
        if len(batch) < row_limit or len(rows) >= max_rows:
            return rows
        start_row += row_limit


FOREIGN = ("en", "ja", "ko", "th", "id", "de", "fr")  # 繁中主站以外的 7 個語系（共 8 語）


def lang_of(page):
    path = urlparse(page).path
    for code in FOREIGN + ("zh-hant",):
        if path.startswith(f"/{code}/") or path == f"/{code}":
            return code
    return "zh"


def short(page):
    return urlparse(page).path or "/"


def r4(x):
    return round(x, 2)


LANG_PREFIX = FOREIGN + ("zh-hant",)


def strip_lang(path):
    for code in LANG_PREFIX:
        if path.startswith(f"/{code}/"):
            return path[len(code) + 1:]
        if path == f"/{code}":
            return "/"
    return path


def ptype(page):
    p = strip_lang(urlparse(page).path or "/")
    if p in ("", "/"):
        return "home"
    if p.startswith("/blog/posts/"):
        return "blog"
    if p.startswith("/blog"):
        return "blog_index"
    if p.startswith("/products/"):
        return "product"
    if p.startswith("/categories/"):
        return "category"
    if p.startswith("/pages/"):
        return "page"
    return "other"


def blog_slug(page):
    p = strip_lang(urlparse(page).path or "/")
    return p[len("/blog/posts/"):].strip("/") if p.startswith("/blog/posts/") else None


T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:6.0f}s] {msg}", flush=True)


AI_REGEX = (r"chatgpt|openai|perplexity|gemini\.google|bard\.google|copilot|claude\.ai|anthropic|you\.com|"
            r"poe\.com|deepseek|grok|x\.ai|meta\.ai|doubao|kimi|moonshot|mistral|phind|felo|genspark")


def ga4(body):
    prop = CONFIG["ga4_property"]
    r = SESSION.post(f"https://analyticsdata.googleapis.com/v1beta/properties/{prop}:runReport", json=body, timeout=120)
    if not r.ok:
        raise RuntimeError(f"GA4 {r.status_code}: {r.text[:400]}")
    j = r.json()
    dims = [d["name"] for d in j.get("dimensionHeaders", [])]
    mets = [m["name"] for m in j.get("metricHeaders", [])]
    rows = []
    for row in j.get("rows", []):
        rows.append([d["value"] for d in row.get("dimensionValues", [])] +
                    [float(m["value"]) for m in row.get("metricValues", [])])
    return dims, mets, rows


GA_METRICS = [{"name": n} for n in ("sessions", "totalUsers", "engagedSessions", "transactions", "purchaseRevenue")]


def ga_ai_filter():
    return {"filter": {"fieldName": "sessionSource", "stringFilter": {"matchType": "PARTIAL_REGEXP", "value": AI_REGEX, "caseSensitive": False}}}


def fetch_ga4(cur_start, end, prev_start, prev_end, trend_start):
    rng = [{"startDate": str(cur_start), "endDate": str(end), "name": "cur"},
           {"startDate": str(prev_start), "endDate": str(prev_end), "name": "prev"}]
    out = {}
    # channels, current vs previous
    _, _, rows = ga4({"dateRanges": rng, "dimensions": [{"name": "sessionDefaultChannelGroup"}],
                      "metrics": GA_METRICS, "limit": 100})
    out["channels"] = rows  # [channel, dateRange, sessions, users, engaged, transactions, revenue]
    # AI sources, current vs previous
    _, _, rows = ga4({"dateRanges": rng, "dimensions": [{"name": "sessionSource"}], "metrics": GA_METRICS,
                      "dimensionFilter": ga_ai_filter(), "limit": 100})
    out["ai_sources"] = rows
    # daily by channel (long trend)
    _, _, rows = ga4({"dateRanges": [{"startDate": str(trend_start), "endDate": str(end)}],
                      "dimensions": [{"name": "date"}, {"name": "sessionDefaultChannelGroup"}],
                      "metrics": GA_METRICS, "limit": 100000})
    out["daily_channel"] = rows
    _, _, rows = ga4({"dateRanges": [{"startDate": str(trend_start), "endDate": str(end)}],
                      "dimensions": [{"name": "date"}], "metrics": GA_METRICS,
                      "dimensionFilter": ga_ai_filter(), "limit": 100000})
    out["daily_ai"] = rows
    # landing pages: organic search and AI
    org = {"filter": {"fieldName": "sessionDefaultChannelGroup", "stringFilter": {"matchType": "EXACT", "value": "Organic Search"}}}
    for key, flt in (("landing_organic", org), ("landing_ai", ga_ai_filter())):
        _, _, rows = ga4({"dateRanges": [rng[0]], "dimensions": [{"name": "landingPagePlusQueryString"}],
                          "metrics": GA_METRICS, "dimensionFilter": flt, "limit": 150,
                          "orderBys": [{"metric": {"metricName": "sessions"}, "desc": True}]})
        out[key] = rows
    # device for organic search
    _, _, rows = ga4({"dateRanges": [rng[0]], "dimensions": [{"name": "deviceCategory"}, {"name": "sessionDefaultChannelGroup"}],
                      "metrics": GA_METRICS, "limit": 200})
    out["device_channel"] = rows
    return out


def fetch_ga4_utm(today):
    """Daily GA4 sessions/orders by source / medium / campaign (+ GA4's channel), for the UTM tab."""
    end = today - timedelta(days=1)
    start = max(date.fromisoformat(CONFIG.get("utm_start", "2026-11-01")), end - timedelta(days=CONFIG.get("utm_days", 120) - 1))
    _, _, rows = ga4({"dateRanges": [{"startDate": str(start), "endDate": str(end)}],
                      "dimensions": [{"name": "date"}, {"name": "sessionSource"}, {"name": "sessionMedium"},
                                     {"name": "sessionCampaignName"}, {"name": "sessionDefaultChannelGroup"}],
                      "metrics": [{"name": "sessions"}, {"name": "transactions"}, {"name": "purchaseRevenue"}],
                      "limit": 250000})
    # date -> YYYY-MM-DD, metrics as ints
    rows = [[f"{r[0][:4]}-{r[0][4:6]}-{r[0][6:]}", r[1], r[2], r[3], r[4], int(r[5]), int(r[6]), round(r[7])] for r in rows]
    return {"start": str(start), "end": str(end), "rows": rows}


UA = {"User-Agent": "Mozilla/5.0 (JSY SEO dashboard bot)"}


def fetch_sitemaps():
    """Per-locale sitemap URL lists (public)."""
    out = {}
    locmap = {"default": "zh", **{c: c for c in FOREIGN}, "zh-hant": "zh-hant"}
    for loc, lg in locmap.items():
        try:
            r = requests.get(f"{CONFIG['site_origin']}/sitemap.xml?locale={loc}", headers=UA, timeout=60)
            r.raise_for_status()
            out[lg] = [u.replace("&amp;", "&") for u in re.findall(r"<loc>([^<]+)</loc>", r.text)]
        except Exception as e:  # noqa: BLE001
            print("sitemap failed", loc, e)
            out[lg] = []
    return out


def load_previous():
    base = CONFIG.get("pages_base_url")
    if not base:
        return {}
    try:
        r = requests.get(base.rstrip("/") + "/data/index_status.json", timeout=60)
        return r.json() if r.ok else {}
    except Exception:  # noqa: BLE001
        return {}


def fetch_title(url):
    try:
        r = requests.get(url, headers=UA, timeout=30)
        m = re.search(r"<title>([^<]*)</title>", r.text)
        if not m:
            return None
        t = html.unescape(m.group(1)).strip()
        return re.sub(r"\s*[|｜]\s*京盛宇.*$", "", t)
    except Exception:  # noqa: BLE001
        return None


def inspect(url):
    body = {"inspectionUrl": url, "siteUrl": CONFIG["site_url"], "languageCode": "zh-TW"}
    r = SESSION.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", json=body, timeout=60)
    if r.status_code == 429:
        raise RuntimeError("quota")
    r.raise_for_status()
    ir = r.json().get("inspectionResult", {}).get("indexStatusResult", {})
    return {
        "verdict": ir.get("verdict"),
        "coverage": ir.get("coverageState"),
        "indexing": ir.get("indexingState"),
        "last_crawl": (ir.get("lastCrawlTime") or "")[:10] or None,
        "google_canonical": ir.get("googleCanonical"),
        "user_canonical": ir.get("userCanonical"),
        "fetch": ir.get("pageFetchState"),
    }


def main():
    global SESSION
    SESSION = get_session()

    today = datetime.now(TPE).date()
    end = today - timedelta(days=3)  # GSC final data lags ~2-3 days
    win = CONFIG["window_days"]
    cur_start = end - timedelta(days=win - 1)
    prev_end = cur_start - timedelta(days=1)
    prev_start = prev_end - timedelta(days=win - 1)
    trend_start = end - timedelta(days=CONFIG["trend_days"] - 1)

    out = {
        "meta": {
            "site": CONFIG["site_url"],
            "generated_at": datetime.now(TPE).isoformat(timespec="minutes"),
            "end": str(end),
            "cur": [str(cur_start), str(end)],
            "prev": [str(prev_start), str(prev_end)],
            "trend_start": str(trend_start),
            "baseline_label": CONFIG["baseline_label"],
            "alert_drop_threshold": CONFIG["alert_drop_threshold"],
            "alert": CONFIG.get("alert", {}),
            "ga4_property": CONFIG.get("ga4_property"),
            "oauth_client_id": CONFIG.get("oauth_web_client_id"),
        }
    }

    # 1. Site-wide daily totals (long trend)
    out["daily"] = [
        [r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])]
        for r in query(trend_start, end, ["date"])
    ]

    # 1b. Provisional days after the final cutoff (shown dashed on the trend chart)
    try:
        out["daily_fresh"] = [
            [r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])]
            for r in query(end + timedelta(days=1), today - timedelta(days=1), ["date"], data_state="all")
            if r["keys"][0] > str(end)
        ]
    except Exception as e:  # noqa: BLE001
        print("fresh daily failed", e)
        out["daily_fresh"] = []
    log("daily done")
    # 2. Pages, current vs previous window
    def page_map(a, b):
        return {r["keys"][0]: r for r in query(a, b, ["page"])}

    cur_pages, prev_pages = page_map(cur_start, end), page_map(prev_start, prev_end)
    lang_tot = defaultdict(lambda: {"clicks": 0, "imp": 0, "pages": 0, "prev_clicks": 0, "prev_imp": 0,
                                    "yoy_clicks": 0, "yoy_imp": 0,
                                    "types": defaultdict(lambda: [0, 0, 0])})
    blog_tot = defaultdict(lambda: {"clicks": 0, "imp": 0, "pages": 0})
    pages = []
    for p, r in cur_pages.items():
        lg = lang_of(p)
        lang_tot[lg]["clicks"] += r["clicks"]
        lang_tot[lg]["imp"] += r["impressions"]
        lang_tot[lg]["pages"] += 1
        t = lang_tot[lg]["types"][ptype(p)]
        t[0] += r["clicks"]
        t[1] += r["impressions"]
        t[2] += 1
        if "/blog/" in p:
            blog_tot[lg]["clicks"] += r["clicks"]
            blog_tot[lg]["imp"] += r["impressions"]
            blog_tot[lg]["pages"] += 1
        pv = prev_pages.get(p)
        pages.append([short(p), lg, r["clicks"], r["impressions"], r4(r["position"]),
                      pv["clicks"] if pv else None, r4(pv["position"]) if pv else None])
    for p, r in prev_pages.items():
        lg = lang_of(p)
        lang_tot[lg]["prev_clicks"] += r["clicks"]
        lang_tot[lg]["prev_imp"] += r["impressions"]
    # Same window one year earlier (364 days keeps weekdays aligned), to tell seasonality from real drops
    try:
        for p, r in page_map(cur_start - timedelta(days=364), end - timedelta(days=364)).items():
            lg = lang_of(p)
            lang_tot[lg]["yoy_clicks"] += r["clicks"]
            lang_tot[lg]["yoy_imp"] += r["impressions"]
    except Exception as e:  # noqa: BLE001
        print("yoy pages failed", e)
    pages.sort(key=lambda x: -x[3])
    out["pages"] = pages[:1500]
    out["lang"] = lang_tot
    out["blog_lang"] = blog_tot

    log("pages done")
    # 3. Queries by language (query x page)
    qp = query(cur_start, end, ["query", "page"], max_rows=75000)
    agg = defaultdict(lambda: [0, 0, 0.0])  # clicks, imp, pos*imp
    for r in qp:
        q, p = r["keys"]
        key = (lang_of(p), q)
        a = agg[key]
        a[0] += r["clicks"]
        a[1] += r["impressions"]
        a[2] += r["position"] * r["impressions"]
    by_lang = defaultdict(list)
    for (lg, q), (c, i, pw) in agg.items():
        by_lang[lg].append([q, c, i, r4(pw / i) if i else None])
    out["queries"] = {lg: sorted(v, key=lambda x: (-x[1], -x[2]))[:400] for lg, v in by_lang.items()}

    log("queries done")
    # 3b. Blog: every article x language (current & previous window, top queries)
    sitemaps = fetch_sitemaps()
    out["sitemap"] = {lg: {"total": len(urls), "types": dict(Counter(ptype(u) for u in urls))}
                      for lg, urls in sitemaps.items()}
    blog = {}
    for u in sitemaps.get("zh", []):
        sl = blog_slug(u)
        if sl:
            blog.setdefault(sl, {"langs": {}, "queries": {}, "in_sitemap": True})
    for p, r in cur_pages.items():
        sl = blog_slug(p)
        if not sl:
            continue
        b = blog.setdefault(sl, {"langs": {}, "queries": {}, "in_sitemap": False})
        pv = prev_pages.get(p)
        b["langs"][lang_of(p)] = [r["clicks"], r["impressions"], r4(r["position"]),
                                  pv["clicks"] if pv else 0, r4(pv["position"]) if pv else None]
    for p, r in prev_pages.items():
        sl = blog_slug(p)
        if sl and sl in blog and lang_of(p) not in blog[sl]["langs"]:
            blog[sl]["langs"][lang_of(p)] = [0, 0, None, r["clicks"], r4(r["position"])]
    bq = defaultdict(list)
    for r in qp:
        q, p = r["keys"]
        sl = blog_slug(p)
        if sl:
            bq[(sl, lang_of(p))].append([q, r["clicks"], r["impressions"], r4(r["position"])])
    for (sl, lg), rows in bq.items():
        if sl in blog:
            blog[sl]["queries"][lg] = sorted(rows, key=lambda x: (-x[1], -x[2]))[:6]

    # 3c. Titles + URL Inspection (cached across runs, rotated within a daily cap)
    prev = load_previous()
    titles = prev.get("titles", {})
    missing = [sl for sl in list(blog)[:400] if sl not in titles]
    with ThreadPoolExecutor(8) as ex:
        for sl, t in zip(missing, ex.map(lambda x: fetch_title(f"{CONFIG['site_origin']}/blog/posts/{x}"), missing)):
            if t:
                titles[sl] = t
    log(f"titles fetched: {len(missing)}")
    status = prev.get("urls", {})
    cand = []
    for sl, b in blog.items():
        if not b["in_sitemap"]:
            continue
        for lg in ("zh",) + FOREIGN:
            pre = "" if lg == "zh" else f"/{lg}"
            cand.append(f"{CONFIG['site_origin']}{pre}/blog/posts/{sl}")
    cand.sort(key=lambda u: (status.get(u) or {}).get("checked", ""))
    def one(u):
        try:
            return u, {**inspect(u), "checked": str(today)}
        except Exception as e:  # noqa: BLE001
            print("inspect failed", u, e, flush=True)
            return u, None
    done = 0
    with ThreadPoolExecutor(6) as ex:
        # 同一天已檢查過就不再檢查（push 觸發的重跑會吃掉 URL Inspection 每日配額，害送索引清單抓不到資料）
        cap = 0 if prev.get("updated") == str(today) and not os.environ.get("FORCE_INSPECT") else CONFIG.get("inspect_per_day", 200)
        for u, res in ex.map(one, cand[:cap]):
            if res:
                status[u] = res
                done += 1
    log(f"inspected {done} URLs")
    (OUT.parent).mkdir(parents=True, exist_ok=True)
    (OUT.parent / "index_status.json").write_text(
        json.dumps({"titles": titles, "urls": status, "updated": str(today)}, ensure_ascii=False), encoding="utf-8")
    out["blog"] = blog

    log("blog + inspection done")
    # 4. Tracked keywords: daily trend + page split (cannibalization)
    tracked = []
    for kw in CONFIG["tracked_keywords"]:
        f = [{"dimension": "query", "operator": "equals", "expression": kw["q"]}]
        days = query(trend_start, end, ["date"], f)
        split = query(cur_start, end, ["page"], f)
        tracked.append({
            "q": kw["q"],
            "baseline": kw.get("baseline"),
            "daily": [[r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])] for r in days],
            "pages": sorted(
                [[short(r["keys"][0]), r["clicks"], r["impressions"], r4(r["position"])] for r in split],
                key=lambda x: -x[2])[:8],
        })
    out["tracked"] = tracked

    log("tracked keywords done")
    # 5. Change log: per-page daily series around the change date
    changes = []
    for ch in CONFIG["changes"]:
        d0 = date.fromisoformat(ch["date"])
        start = max(trend_start, d0 - timedelta(days=56))
        f = [{"dimension": "page", "operator": "equals", "expression": CONFIG["site_origin"] + ch["path"]}]
        days = query(start, end, ["date"], f)
        top_q = query(max(d0, cur_start), end, ["query"], f, row_limit=10, max_rows=10) if max(d0, cur_start) <= end else []
        changes.append({**ch,
                        "daily": [[r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])] for r in days],
                        "top_queries": [[r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])] for r in top_q]})
    out["changes"] = changes

    # 6. Search Console: device + country
    out["gsc_device"] = [[r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])]
                         for r in query(cur_start, end, ["device"])]
    out["gsc_country"] = sorted([[r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])]
                                 for r in query(cur_start, end, ["country"])], key=lambda x: -x[2])[:20]
    log("gsc device/country done")

    # 7. GA4: traffic & conversions (optional; needs analytics.readonly on the token)
    if CONFIG.get("ga4_property"):
        try:
            out["ga4"] = fetch_ga4(cur_start, end, prev_start, prev_end, trend_start)
            log("ga4 done")
            out["ga4_utm"] = fetch_ga4_utm(today)
            log(f"ga4 utm done ({len(out['ga4_utm']['rows'])} rows)")
        except Exception as e:  # noqa: BLE001
            out["ga4_error"] = str(e)[:300]
            log(f"ga4 failed: {e}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB), data through {end}")


if __name__ == "__main__":
    main()
