import fetch_gsc as g
from datetime import date
from collections import defaultdict
from urllib.parse import urlparse
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]; S='^'+O.replace('.','\\.')
a,b=date(2026,9,29),date(2026,12,27)
f=[{"dimension":"page","operator":"includingRegex","expression":S+'/blog/posts/'},{"dimension":"country","operator":"equals","expression":"twn"}]
Q=defaultdict(list)
for r in g.query(a,b,["query","page"],f): Q[r['keys'][0]].append((urlparse(r['keys'][1]).path.split('/')[-1],r))
L=[]
for q,v in Q.items():
  t=sum(x['impressions'] for _,x in v); v=[(p,x) for p,x in v if x['impressions']>=max(10,.1*t)]
  if t>=80 and len(v)>1: L.append((t,q,sorted(v,key=lambda y:-y[1]['impressions'])))
for t,q,v in sorted(L,key=lambda y:-y[0])[:70]: print('ZZ DUP',q,t,'|',' ; '.join(f"{p} {x['clicks']}/{x['impressions']}/{x['position']:.1f}" for p,x in v[:4]))
P=[(r['keys'][0],r) for r in g.query(a,b,["page"],f)]
for u,r in sorted(P,key=lambda y:-y[1]['clicks']): print('ZZ PG',urlparse(u).path.split('/')[-1],f"{r['clicks']}/{r['impressions']}/{r['position']:.1f}")
a=date(2026,11,30)
for l,s in [('en','baojhong-tea'),('en','bao-brew'),('en','jingsyuan'),('ja','jingsyuan'),('ja','oriental-beauty'),('ja','taiwan-tea'),('ja','white-tea-benefit'),('ja','tea-caffeine')]:
  f=[{"dimension":"page","operator":"equals","expression":f"{O}/{l}/blog/posts/{s}"}]
  rs=g.query(a,b,["query"],f); cs=g.query(a,b,["country"],f)
  print('ZZ Q',l,s,'|',' ; '.join(f"{x['keys'][0]} {x['clicks']}/{x['impressions']}/{x['position']:.1f}" for x in sorted(rs,key=lambda r:(-r['clicks'],-r['impressions']))[:14]))
  print('ZZ C',l,s,'|',' ; '.join(f"{x['keys'][0]} {x['clicks']}/{x['impressions']}/{x['position']:.1f}" for x in sorted(cs,key=lambda r:-r['impressions'])[:7]))
