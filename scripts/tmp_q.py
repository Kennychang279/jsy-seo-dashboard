import fetch_gsc as g
from datetime import date,timedelta
from collections import defaultdict
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
eq=lambda d,v:{"dimension":d,"operator":"equals","expression":v}
tw=eq("country","twn")
S={'ART':[eq("page",O+"/blog/posts/jingsyuan"),tw],'ZH':[eq("page",O+"/zh-hant/blog/posts/jingsyuan"),tw],'PG':[eq("page",O+"/pages/jingsyuan"),tw],'SITE':[tw]}
for lab,f in S.items():
  for q in ('金萱是什麼茶','金萱茶','金萱',None):
    if q is None and lab=='SITE': continue
    A=defaultdict(lambda:[0,0,0.0])
    for r in g.query(date(2025,8,28),date(2026,12,26),["date"],f+([eq("query",q)] if q else [])):
      d=date.fromisoformat(r['keys'][0]); ks=['M'+str(d)[:7]]
      if d>=date(2026,9,7): ks.append('W'+str(d-timedelta(days=d.weekday())))
      for k in ks:
        a=A[k];a[0]+=r['clicks'];a[1]+=r['impressions'];a[2]+=r['impressions']*r['position']
    for p in 'MW':
      print('ZZ',lab,q or 'ALL',p,' '.join(f"{k[3:]}:{a[0]}/{a[1]}/{a[2]/a[1]:.1f}" for k,a in sorted(A.items()) if k[0]==p and a[1]))
