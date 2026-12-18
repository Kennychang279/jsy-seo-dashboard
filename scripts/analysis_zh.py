"""One-off: find zh pages whose <title>/description are not Chinese (translation written into the wrong locale)."""
import re, html, requests, sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
import inspect_urls as iu
UA = {"User-Agent": "Mozilla/5.0 (JSY SEO dashboard bot)"}
x = requests.get("https://www.jsy-tea.com/sitemap.xml?locale=default", headers=UA, timeout=60).text
urls = [u.replace("&amp;", "&") for u in re.findall(r"<loc>([^<]+)</loc>", x)]
print("raw", len(urls), x[:200].replace("\n", " "))
urls = [u for u in urls if not re.search(r"jsy-tea\.com/(en|ja|ko|th|id|de|fr|zh-hant)(/|$)", u)]
print("zh urls", len(urls))
han = re.compile(r"[\u4e00-\u9fff]")
def chk(u):
    try: t = requests.get(u, headers=UA, timeout=60).text
    except Exception as e: return u, "ERR", str(e), ""
    g = lambda rx: html.unescape((re.search(rx, t, re.S | re.I) or [None, ""])[1]).strip()
    return u, g(r"<title>(.*?)</title>"), g(r'<meta name="description" content="([^"]*)"'), g(r"<h1[^>]*>(.*?)</h1>")
bad = 0
with ThreadPoolExecutor(8) as ex:
    for u, ti, de, h1 in ex.map(chk, urls):
        if ti == "ERR": print("ERR", u, de); continue
        if not han.search(ti) or (de and not han.search(de)):
            bad += 1; print("BAD", u.replace("https://www.jsy-tea.com", ""), "| T:", ti[:80], "| D:", de[:60])
print("bad", bad)
