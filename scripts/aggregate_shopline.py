"""Aggregate Shopline orders into daily UTM rows for the dashboard.

Usage:
  python scripts/aggregate_shopline.py --since 2026-12-06 orders1.json [orders2.json ...]

Input files may be either
  * a raw Shopline MCP `shopline_get_orders` result (list with {"type":"text","text": "{...items...}"}), or
  * a plain JSON list of order objects, or {"items": [...]}.
Only these order fields are used: created_at, status, total.dollars, utm_data.{utm_source,utm_medium,utm_campaign}.

Rows in data/shopline_utm.json with date >= --since are replaced by the new aggregation, so
re-running for an overlapping window never double counts. Order IDs and customer data are never written.
"""
import argparse
import json
import os
from collections import defaultdict
from datetime import datetime, timedelta, timezone

TPE = timezone(timedelta(hours=8))
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "shopline_utm.json")


def load_items(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list) and data and isinstance(data[0], dict) and data[0].get("type") == "text":
        data = json.loads(data[0]["text"])
    if isinstance(data, dict):
        data = data.get("items", [])
    return data


def norm(v):
    v = (v or "").strip()
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", required=True, help="first Taipei date (YYYY-MM-DD) covered completely by the inputs")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()

    seen, items = set(), []
    for p in a.files:
        for it in load_items(p):
            key = it.get("id") or (it.get("created_at"), (it.get("total") or {}).get("dollars"))
            if key in seen:
                continue
            seen.add(key)
            items.append(it)

    agg = defaultdict(lambda: [0, 0.0, 0, 0.0])  # orders, revenue, cancelled, cancelled_revenue
    for it in items:
        ts = datetime.fromisoformat(it["created_at"].replace("Z", "+00:00")).astimezone(TPE)
        d = ts.date().isoformat()
        if d < a.since:
            continue
        u = it.get("utm_data") or {}
        k = (d, norm(u.get("utm_source")), norm(u.get("utm_medium")), norm(u.get("utm_campaign")))
        amt = float((it.get("total") or {}).get("dollars") or 0)
        if it.get("status") == "cancelled":
            agg[k][2] += 1
            agg[k][3] += amt
        else:
            agg[k][0] += 1
            agg[k][1] += amt

    old = {"rows": []}
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as f:
            old = json.load(f)
    rows = [r for r in old.get("rows", []) if r[0] < a.since]
    rows += [[*k, v[0], round(v[1]), v[2], round(v[3])] for k, v in agg.items()]
    rows.sort()
    out = {
        "updated": datetime.now(TPE).isoformat(timespec="minutes"),
        "first_date": rows[0][0] if rows else None,
        "last_date": rows[-1][0] if rows else None,
        "columns": ["date", "utm_source", "utm_medium", "utm_campaign", "orders", "revenue", "cancelled", "cancelled_revenue"],
        "rows": rows,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(items)} orders read, {len(agg)} new rows, {len(rows)} total rows, {out['first_date']}..{out['last_date']}")


if __name__ == "__main__":
    main()
