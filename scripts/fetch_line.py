"""每日抓 LINE 官方帳號的訊息發送數，寫入 data/line_sends.json（儀表板「LINE 成效」分頁用）。

需要 GitHub Secret `LINE_CHANNEL_TOKEN`（LINE Developers → Messaging API → Channel access token）。
沒有設定時直接略過，不會讓排程失敗。

API：GET https://api.line.me/v2/bot/insight/message/delivery?date=YYYYMMDD
（日期以日本時間 UTC+9 計算；統計含 LINE 後台群發、分眾，以及 MAAC 等工具經 API 發送的訊息。）
各活動的開封、點擊等明細目前 API 拿不到，可手動填在 line_sends.json 的 "campaigns"（見 README）。
"""
import json, os, sys, time
from datetime import date, timedelta
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "line_sends.json")
TOKEN = os.environ.get("LINE_CHANNEL_TOKEN", "").strip()
KEYS = ["broadcast", "targeting", "apiBroadcast", "apiNarrowcast", "apiMulticast", "apiPush",
        "autoResponse", "welcomeResponse", "chat", "apiReply"]


def main():
    data = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    data.setdefault("daily", {})
    data.setdefault("campaigns", [])
    if not TOKEN:
        print("LINE_CHANNEL_TOKEN not set; skip"); return
    h = {"Authorization": f"Bearer {TOKEN}"}
    today = date.today()
    for n in range(2, 46):  # LINE 統計約隔 1–2 天才完成
        d = today - timedelta(days=n)
        k = d.isoformat()
        if data["daily"].get(k, {}).get("status") == "ready":
            continue
        try:
            r = requests.get("https://api.line.me/v2/bot/insight/message/delivery",
                             params={"date": d.strftime("%Y%m%d")}, headers=h, timeout=30)
        except Exception as e:  # noqa: BLE001
            print("fail", k, e); continue
        if r.status_code == 401:
            print("LINE token invalid (401)"); sys.exit(0)
        if r.status_code != 200:
            print("http", r.status_code, k, r.text[:200]); continue
        j = r.json()
        row = {"status": j.get("status")}
        for kk in KEYS:
            if j.get(kk) is not None:
                row[kk] = j[kk]
        data["daily"][k] = row
        time.sleep(0.2)
    try:
        r = requests.get("https://api.line.me/v2/bot/insight/followers",
                         params={"date": (today - timedelta(days=2)).strftime("%Y%m%d")}, headers=h, timeout=30)
        if r.status_code == 200 and r.json().get("status") == "ready":
            data["followers"] = {"date": str(today - timedelta(days=2)), **{k: r.json().get(k) for k in ("followers", "targetedReaches", "blocks")}}
    except Exception as e:  # noqa: BLE001
        print("followers fail", e)
    data["daily"] = dict(sorted(data["daily"].items()))
    data["updated"] = str(today)
    data["source"] = "LINE Messaging API"
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("days", len(data["daily"]))


if __name__ == "__main__":
    main()
