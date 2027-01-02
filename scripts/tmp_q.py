import fetch_gsc as g
from datetime import date
from concurrent.futures import ThreadPoolExecutor
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
eq=lambda d,v:{"dimension":d,"operator":"equals","expression":v}
tw=[eq("country","twn")]
B='/blog/posts/'
P=[('rock-tea','',tw,['岩茶','岩茶是什麼','武夷岩茶']),('white-tea-brew','',tw,['白茶泡法','白茶怎麼泡']),('baojhong-tea','',tw,['包種茶是什麼茶','包種茶','包種茶是綠茶嗎']),('white-tea-benefit','',tw,['白茶是什麼','白茶','白茶功效']),
('dayuling-oolong-tea','',tw,['大禹嶺','大禹嶺茶葉','大禹嶺茶']),('tea-tray','',tw,['茶盤','茶盤推薦']),('formosana','',tw,['小綠葉蟬','小葉綠蟬']),('cover-cup','',tw,['蓋杯','蓋碗']),
('baojhong-tea','/en',[],['pouchong tea','pouchong']),('jingsyuan','/en',[],['jin xuan tea','jin xuan']),('jingsyuan','/ja',[],['金萱茶','金萱茶とは','キンセン茶 入れ方']),('taiwan-tea','/ja',[],['台湾 お茶 有名','台湾茶 種類'])]
W=[('PRE',date(2026,12,21),date(2026,12,27)),('POST',date(2026,12,30),date(2027,1,2))]+[(f'd{d.month}/{d.day}',d,d) for d in (date(2026,12,29),date(2026,12,30),date(2026,12,31),date(2027,1,1))]
def run(a):
  s,l,f,qs=a; out=[]
  for lab,pre in (('MAIN',l),)+((('ZH','/zh-hant'),) if not l else ()):
    for q in [None]+qs:
      c=[]
      for n,x,y in W:
        r=g.query(x,y,[],[eq("page",O+pre+B+s)]+f+([eq("query",q)] if q else []),data_state="all")
        if r: r=r[0]; c.append(f"{n}:{r['clicks']}/{r['impressions']}/{r['position']:.1f}")
      out.append(f"ZZ {l or 'zh'} {s} {lab} {q or 'ALL'} "+' '.join(c))
  r=g.SESSION.post('https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',json={"inspectionUrl":O+l+B+s,"siteUrl":g.CONFIG["site_url"]},timeout=120).json()
  i=r.get('inspectionResult',{}).get('indexStatusResult',{})
  out.append(f"ZZ {l or 'zh'} {s} CRAWL {i.get('lastCrawlTime')} {i.get('coverageState')} canon={i.get('googleCanonical')}")
  return out
with ThreadPoolExecutor(4) as e:
  for o in e.map(run,P): print('\n'.join(o))
