import fetch_gsc as g
g.SESSION=g.get_session()
P={'12/7-13':('2026-12-07','2026-12-13'),'12/14-20':('2026-12-14','2026-12-20'),'12/21-26':('2026-12-21','2026-12-26'),'12/10-17':('2026-12-10','2026-12-17'),'12/19-26':('2026-12-19','2026-12-26')}
pg={"dimension":"page","operator":"equals","expression":g.CONFIG["site_origin"]+"/blog/posts/jingsyuan"}
tw={"dimension":"country","operator":"equals","expression":"twn"}
from datetime import date
for lab,f in {'SITE_ALL':[],'SITE_TW':[tw],'PAGE_ALL':[pg],'PAGE_TW':[pg,tw]}.items():
  for n,(a,b) in P.items():
    a,b=map(date.fromisoformat,(a,b))
    for q in ('金萱茶','金萱','金萱是什麼茶'):
      for r in g.query(a,b,[],f+[{"dimension":"query","operator":"equals","expression":q}]):
        print('ZZ',lab,n,q,r['clicks'],r['impressions'],round(r['position'],1))
    if 'PAGE' in lab:
      for r in g.query(a,b,[],f): print('ZZ',lab,n,'PAGETOTAL',r['clicks'],r['impressions'],round(r['position'],1))
for n in ('12/14-20','12/21-26'):
  a,b=map(date.fromisoformat,P[n])
  for d in ('page','device'):
    for r in g.query(a,b,[d],[tw,{"dimension":"query","operator":"equals","expression":"金萱是什麼茶"}]): print('ZZ TW',d,n,r['keys'],r['clicks'],r['impressions'],round(r['position'],1))
