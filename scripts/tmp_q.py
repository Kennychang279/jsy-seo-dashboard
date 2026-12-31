import fetch_gsc as g
from datetime import date
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
eq=lambda d,v:{"dimension":d,"operator":"equals","expression":v}
tw=eq("country","twn")
for lab,p in (('MAIN','/blog/posts/jingsyuan'),('ZH','/zh-hant/blog/posts/jingsyuan')):
  f=[eq("page",O+p),tw]
  for q in ('金萱茶','金萱','金萱是什麼茶',None):
    ff=f+([eq("query",q)] if q else [])
    for r in g.query(date(2026,12,21),date(2026,12,26),[],ff,data_state="all"): print('ZZ',lab,q,'BASE',r['clicks'],r['impressions'],round(r['position'],1))
    for r in g.query(date(2026,12,27),date(2026,12,31),["date"],ff,data_state="all"): print('ZZ',lab,q,r['keys'][0],r['clicks'],r['impressions'],round(r['position'],1))
    for r in g.query(date(2026,12,29),date(2026,12,31),[],ff,data_state="all"): print('ZZ',lab,q,'SINCE1229',r['clicks'],r['impressions'],round(r['position'],1))
