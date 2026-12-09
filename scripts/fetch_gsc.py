"""Pull Google Search Console data for jsy-tea.com and write site/data/seo_data.json.

Runs daily in GitHub Actions. Auth: a Google Cloud service account whose JSON key
is passed in the GSC_SA_KEY environment variable (a GitHub secret). The service
account's email must be added as a user on the Search Console property.
"""
import json
import os
import sys
import time
from collections import defaultdict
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
SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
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
            token_uri="https://oauth2.googleapis.com/token", scopes=SCOPES)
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


def query(start, end, dims, filters=None, row_limit=25000, max_rows=100000):
    url = API.format(quote(CONFIG["site_url"], safe=""))
    rows, start_row = [], 0
    while True:
        body = {
            "startDate": str(start),
            "endDate": str(end),
            "dimensions": dims,
            "rowLimit": row_limit,
            "startRow": start_row,
            "dataState": "final",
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


def lang_of(page):
    path = urlparse(page).path
    for code in ("en", "ja", "ko", "zh-hant"):
        if path.startswith(f"/{code}/") or path == f"/{code}":
            return code
    return "zh"


def short(page):
    return urlparse(page).path or "/"


def r4(x):
    return round(x, 2)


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
        }
    }

    # 1. Site-wide daily totals (long trend)
    out["daily"] = [
        [r["keys"][0], r["clicks"], r["impressions"], r4(r["position"])]
        for r in query(trend_start, end, ["date"])
    ]

    # 2. Pages, current vs previous window
    def page_map(a, b):
        return {r["keys"][0]: r for r in query(a, b, ["page"])}

    cur_pages, prev_pages = page_map(cur_start, end), page_map(prev_start, prev_end)
    lang_tot = defaultdict(lambda: {"clicks": 0, "imp": 0, "pages": 0, "prev_clicks": 0, "prev_imp": 0})
    blog_tot = defaultdict(lambda: {"clicks": 0, "imp": 0, "pages": 0})
    pages = []
    for p, r in cur_pages.items():
        lg = lang_of(p)
        lang_tot[lg]["clicks"] += r["clicks"]
        lang_tot[lg]["imp"] += r["impressions"]
        lang_tot[lg]["pages"] += 1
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
    pages.sort(key=lambda x: -x[3])
    out["pages"] = pages[:1500]
    out["lang"] = lang_tot
    out["blog_lang"] = blog_tot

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

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB), data through {end}")


if __name__ == "__main__":
    main()
