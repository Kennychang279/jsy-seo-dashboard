"""Merge Windsor.ai ad pulls into data/ads.json for the dashboard's 廣告成效 tab.

Usage:
  python scripts/merge_ads.py --platform meta  meta_pull.json
  python scripts/merge_ads.py --platform google google_pull.json

Input: a Windsor get_data result ({"data":[...]}, or the MCP text wrapper, or a plain list).
Meta fields: date, campaign, spend, impressions, clicks, actions_purchase, action_values_purchase
Google fields: date, campaign, spend, impressions, clicks, conversions, conversion_value
For the given platform, every date present in the new pull replaces the stored rows of that date,
so re-running an overlapping window never double counts. History older than the pull is kept
(Windsor's trial only returns the last 30 days).
"""
import argparse, json, os
from datetime import datetime, timedelta, timezone

TPE = timezone(timedelta(hours=8))
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "ads.json")
COLS = ["platform", "date", "campaign", "spend", "impressions", "clicks", "purchases", "purchase_value"]


def load(path):
    d = json.load(open(path, encoding="utf-8"))
    if isinstance(d, list) and d and isinstance(d[0], dict) and d[0].get("type") == "text":
        d = json.loads(d[0]["text"])
    if isinstance(d, dict):
        d = d.get("data") or d.get("rows") or []
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--platform", required=True, choices=["meta", "google"])
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    new = []
    for f in a.files:
        for r in load(f):
            p = r.get("actions_purchase", r.get("conversions", 0)) or 0
            v = r.get("action_values_purchase", r.get("conversion_value", 0)) or 0
            sp = r.get("spend") or 0
            if not (sp or p or r.get("impressions")):
                continue
            new.append([a.platform, r["date"], r.get("campaign") or "", round(float(sp), 2), int(r.get("impressions") or 0),
                        int(r.get("clicks") or 0), round(float(p), 2), round(float(v), 2)])
    old = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {"rows": []}
    dates = {r[1] for r in new}
    rows = [r for r in old.get("rows", []) if not (r[0] == a.platform and r[1] in dates)] + new
    rows.sort(key=lambda r: (r[1], r[0], r[2]))
    out = {"updated": datetime.now(TPE).strftime("%Y-%m-%dT%H:%M+08:00"), "columns": COLS,
           "first_date": rows[0][1] if rows else None, "last_date": rows[-1][1] if rows else None, "rows": rows}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(a.platform, "new rows", len(new), "dates", min(dates) if dates else None, "-", max(dates) if dates else None, "total", len(rows))


if __name__ == "__main__":
    main()
