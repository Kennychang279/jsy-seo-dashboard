import fetch_gsc as g
from datetime import date
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
f=[{"dimension":"page","operator":"equals","expression":O+"/blog/posts/jingsyuan"},{"dimension":"country","operator":"equals","expression":"twn"}]
for lab,a,b in (('BEST',date(2025,11,1),date(2026,3,31)),('SEP',date(2026,8,31),date(2026,10,4)),('NOW',date(2026,11,29),date(2026,12,26))):
  rows=g.query(a,b,["query"],f); rows.sort(key=lambda r:-r['impressions'])
  for r in rows[:28]: print('ZZ',lab,r['keys'][0],r['clicks'],r['impressions'],f"{100*r['clicks']/r['impressions']:.1f}%",round(r['position'],1))
