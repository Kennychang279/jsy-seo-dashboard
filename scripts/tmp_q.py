import fetch_gsc as g,json
from datetime import date
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
eq=lambda d,v:{"dimension":d,"operator":"equals","expression":v}
A=[eq("page",O+"/blog/posts/jingsyuan"),eq("country","twn")]
for st in ("final","all"):
  for q in ("金萱茶","金萱","金萱是什麼茶",None):
    for r in g.query(date(2026,12,21),date(2026,12,29),["date"],A+([eq("query",q)] if q else []),data_state=st):
      print('ZZ',st,q or 'ALL',r['keys'][0],r['clicks'],r['impressions'],round(r['position'],1))
for r in g.query(date(2026,12,27),date(2026,12,29),["date","query"],A,data_state="all"):
  if r['impressions']>=5: print('ZZ Q',r['keys'],r['clicks'],r['impressions'],round(r['position'],1))
for u in ("/blog/posts/jingsyuan","/zh-hant/blog/posts/jingsyuan"):
  try: print('ZZ INSPECT',u,json.dumps(g.inspect(O+u),ensure_ascii=False)[:900])
  except Exception as e: print('ZZ INSPECT ERR',u,type(e).__name__)
