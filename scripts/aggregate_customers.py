"""Aggregate Shopline order-report exports (.xls) into data/customer_profile.json.

Usage:
  python scripts/aggregate_customers.py --orders <order exports...> --items <exports with product columns...>

--orders: Shopline「匯出訂單報表」files with order-level columns (one row per order, or the first row of each
          order when product columns are included). Used for country, delivery, member tier, new vs returning,
          order value. Should cover as long a history as possible.
--items:  exports that include 商品名稱／商品結帳價／數量 (one row per line item). Used for top products,
          payment method, discount use and Taiwan city.

Only monthly aggregates are written. Order numbers, customer IDs, names, emails, phones and addresses never
leave this script. Groups with fewer than MIN orders in a month are folded into「其他」.
"""
import argparse
import json
import os
import re
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import pandas as pd

TPE = timezone(timedelta(hours=8))
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "customer_profile.json")
MIN = 3
TOP_PRODUCTS = 150

COUNTRY = {
    "台灣": "台灣", "TW": "台灣", "Taiwan": "台灣",
    "Hong Kong": "香港", "HK": "香港", "Macao": "澳門", "Macau": "澳門",
    "Japan": "日本", "JP": "日本", "Korea (Republic of)": "韓國", "KR": "韓國",
    "United States of America": "美國", "US": "美國", "Singapore": "新加坡", "SG": "新加坡",
    "Malaysia": "馬來西亞", "MY": "馬來西亞", "China": "中國", "CN": "中國", "Canada": "加拿大", "CA": "加拿大",
    "United Kingdom of Great Britain and Northern Ireland": "英國", "Australia": "澳洲",
}
OVERSEAS_SHIP = [("香港", "香港"), ("澳門", "澳門"), ("日本", "日本"), ("韓國", "韓國"), ("新加坡", "新加坡"),
                 ("馬來西亞", "馬來西亞"), ("美國", "美國")]
AOV = [(500, "500 以下"), (1000, "500–999"), (2000, "1,000–1,999"), (3000, "2,000–2,999"),
       (5000, "3,000–4,999"), (10 ** 12, "5,000 以上")]


def s(v):
    return "" if pd.isna(v) else str(v).strip()


def country(row):
    c = s(row["國家／地區"])
    if c:
        return COUNTRY.get(c, c)
    ship = s(row["送貨方式"])
    if "海外" in ship or "跨境" in ship:
        for k, v in OVERSEAS_SHIP:
            if k in ship:
                return v
        return "海外（未填）"
    return "台灣"


def delivery(ship):
    if "海外" in ship or "跨境" in ship:
        return "海外寄送"
    if "貨到付款" in ship:
        return "宅配（貨到付款）"
    if "7-11" in ship or "全家" in ship or "萊爾富" in ship or "OK" in ship:
        return "超商取貨"
    if "黑貓" in ship or "宅配" in ship or "郵局" in ship:
        return "宅配"
    if "自取" in ship or "門市" in ship:
        return "門市自取"
    return "其他"


def tier(v):
    v = s(v)
    return v.replace("會員", "") if v else "一般會員"


def aov(x):
    for lim, name in AOV:
        if x < lim:
            return name


def pay(v):
    v = s(v)
    if v.startswith("信用卡"):
        return "信用卡"
    if "貨到付款" in v:
        return "貨到付款"
    if "ATM" in v or "轉帳" in v:
        return "ATM／轉帳"
    if "PayPal" in v:
        return "PayPal"
    return v or "其他"


def category(name):
    n = name
    if "氣泡" in n:
        return "氣泡飲"
    if "禮盒" in n or "禮袋" in n or "御守" in n:
        return "禮盒"
    if "提袋" in n or "卡片" in n or "賀卡" in n:
        return "提袋・卡片"
    if re.search(r"杯|壺|茶具|茶盤|濾|瓶", n):
        return "茶具"
    if "鳳梨酥" in n or "點心" in n:
        return "點心"
    if "茶包" in n or "袋茶" in n:
        return "茶包"
    if re.search(r"\d+\s*g|茶葉|罐", n, re.I):
        return "茶葉"
    return "其他"


def bump(d, k, n=1, r=0.0):
    x = d.setdefault(k, [0, 0])
    x[0] += n
    x[1] += r


def fold(d):
    """Fold groups with fewer than MIN orders into 其他 and round revenue."""
    out, oth = {}, [0, 0]
    for k, (n, r) in d.items():
        if n < MIN and k != "其他":
            oth[0] += n
            oth[1] += r
        else:
            out[k] = [n, round(r)]
    if "其他" in d:
        oth[0] += d["其他"][0]
        oth[1] += d["其他"][1]
        out.pop("其他", None)
    if oth[0]:
        out["其他"] = [oth[0], round(oth[1])]
    return out


def load(paths):
    frames = [pd.read_excel(p) for p in paths]
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--orders", nargs="+", required=True)
    ap.add_argument("--items", nargs="*", default=[])
    a = ap.parse_args()

    od = load(a.orders + a.items)
    od = od[od["訂單合計"].notna()].drop_duplicates("訂單號碼")
    od["dt"] = pd.to_datetime(od["訂單日期"])
    od = od.sort_values("dt")
    od["m"] = od["dt"].dt.strftime("%Y-%m")
    ok = od[od["訂單狀態"] != "已取消"].copy()

    first = {}
    for cid, dt in zip(ok["顧客 ID"], ok["dt"]):
        if s(cid) and cid not in first:
            first[cid] = dt

    M = defaultdict(lambda: defaultdict(dict))
    tot = defaultdict(lambda: [0, 0.0, set()])
    for _, r in ok.iterrows():
        m, amt, cid = r["m"], float(r["訂單合計"]), s(r["顧客 ID"])
        t = tot[m]
        t[0] += 1
        t[1] += amt
        if cid:
            t[2].add(cid)
        bump(M[m]["country"], country(r), 1, amt)
        bump(M[m]["delivery"], delivery(s(r["送貨方式"])), 1, amt)
        bump(M[m]["tier"], tier(r["會員等級"]), 1, amt)
        bump(M[m]["aov"], aov(amt), 1, amt)
        bump(M[m]["newret"], "首購" if cid and first.get(cid) == r["dt"] else "回購", 1, amt)

    months = {}
    for m in sorted(tot):
        n, rev, cs = tot[m]
        e = {"orders": n, "revenue": round(rev), "customers": len(cs),
             "cancelled": int(((od["m"] == m) & (od["訂單狀態"] == "已取消")).sum())}
        for k, v in M[m].items():
            e[k] = fold(v)
        months[m] = e

    item_first = None
    if a.items:
        it = load(a.items)
        o1 = it[it["訂單合計"].notna()].drop_duplicates("訂單號碼")
        st = dict(zip(o1["訂單號碼"], o1["訂單狀態"]))
        dts = dict(zip(o1["訂單號碼"], pd.to_datetime(o1["訂單日期"])))
        item_first = min(dts.values()).date().isoformat()
        P = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))  # qty, revenue, orders
        C = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
        seen = set()
        for _, r in it.iterrows():
            oid = r["訂單號碼"]
            if st.get(oid) == "已取消":
                continue
            price, qty = float(r["商品結帳價"] or 0), int(r["數量"] or 0)
            if price <= 0 or qty <= 0:
                continue
            m = dts[oid].strftime("%Y-%m")
            name = re.sub(r"^(【[^】]*】\s*)+", "", s(r["商品名稱"])) or s(r["商品名稱"])  # 去掉活動前綴，同商品合併
            p = P[m][name]
            p[0] += qty
            p[1] += price * qty
            if (oid, name) not in seen:
                p[2] += 1
            c = C[m][category(name)]
            c[0] += qty
            c[1] += price * qty
            if (oid, "cat", category(name)) not in seen:
                c[2] += 1
            seen.add((oid, name))
            seen.add((oid, "cat", category(name)))
        for _, r in o1.iterrows():
            if r["訂單狀態"] == "已取消":
                continue
            m = dts[r["訂單號碼"]].strftime("%Y-%m")
            e = months.setdefault(m, {})
            amt = float(r["訂單合計"])
            bump(e.setdefault("_pay", {}), pay(r["付款方式"]), 1, amt)
            disc = float(r["優惠折扣"] or 0) if not pd.isna(r["優惠折扣"]) else 0
            cred = float(r["折抵購物金"] or 0) if not pd.isna(r["折抵購物金"]) else 0
            bump(e.setdefault("_promo", {}), "用了優惠或購物金" if (disc > 0 or cred > 0) else "原價", 1, amt)
            city = s(r["城市"])
            if city and country(r) == "台灣":
                bump(e.setdefault("_city", {}), city.replace("臺", "台"), 1, amt)
        for m, e in months.items():
            for k in ("_pay", "_promo", "_city"):
                if k in e:
                    e[k[1:]] = fold(e.pop(k))
            if m in P:
                rows = sorted(P[m].items(), key=lambda kv: -kv[1][1])
                top = [[n, q, round(rv), o] for n, (q, rv, o) in rows[:TOP_PRODUCTS] if o >= MIN]
                rest = [v for n, v in rows if not any(n == t[0] for t in top)]
                if rest:
                    top.append(["其他商品", sum(v[0] for v in rest), round(sum(v[1] for v in rest)), sum(v[2] for v in rest)])
                e["products"] = top
                e["categories"] = {k: [q, round(rv), o] for k, (q, rv, o) in C[m].items()}

    out = {
        "updated": datetime.now(TPE).isoformat(timespec="minutes"),
        "first_date": od["dt"].min().date().isoformat(),
        "last_date": od["dt"].max().date().isoformat(),
        "items_first_date": item_first,
        "note": "只含每月彙總；不含任何訂單編號或顧客資料。少於 3 筆的組別併入「其他」。",
        "months": months,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(len(months), "months", out["first_date"], "~", out["last_date"], "items from", item_first,
          os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
