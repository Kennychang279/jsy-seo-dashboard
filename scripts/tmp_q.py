import fetch_gsc as g
from datetime import date
from collections import defaultdict
from urllib.parse import urlparse
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
a,b=date(2026,11,30),date(2026,12,27); a0,b0=date(2026,8,31),date(2026,9,27)
def run(lab,rx,cty,top,nq):
  f=[{"dimension":"page","operator":"includingRegex","expression":rx}]+([{"dimension":"country","operator":"equals","expression":cty}] if cty else [])
  P={r['keys'][0]:r for r in g.query(a,b,["page"],f)}
  P0={r['keys'][0]:r for r in g.query(a0,b0,["page"],f)}
  Q=defaultdict(list)
  for r in g.query(a,b,["page","query"],f): Q[r['keys'][0]].append(r)
  for u in sorted(P,key=lambda u:-P[u]['impressions'])[:top]:
    r=P[u];o=P0.get(u)
    qs=sorted(Q[u],key=lambda r:-r['impressions'])[:nq]
    print('ZZ',lab,urlparse(u).path,f"{r['clicks']}/{r['impressions']}/{r['position']:.1f}","SEP",f"{o['clicks']}/{o['impressions']}/{o['position']:.1f}" if o else '-','|',' ; '.join(f"{x['keys'][1]} {x['clicks']}/{x['impressions']}/{x['position']:.1f}" for x in qs))
S='^'+O.replace('.','\\.')
run('TW',S+'/blog/posts/','twn',60,6)
run('EN',S+'/en/blog/posts/',None,25,5)
run('JA',S+'/ja/blog/posts/',None,25,5)
