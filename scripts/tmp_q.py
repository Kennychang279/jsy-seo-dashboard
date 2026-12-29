import fetch_gsc as g
g.SESSION=g.get_session()
O=g.CONFIG["site_origin"]
for u in ("/blog/posts/jingsyuan","/zh-hant/blog/posts/jingsyuan"):
  r=g.SESSION.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",json={"inspectionUrl":O+u,"siteUrl":g.CONFIG["site_url"],"languageCode":"zh-TW"},timeout=120)
  s=r.json().get("inspectionResult",{}).get("indexStatusResult",{})
  print('ZZ',u,r.status_code,s.get("lastCrawlTime"),s.get("crawledAs"),s.get("coverageState"))
