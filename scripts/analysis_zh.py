"""One-off: print current title/description/H1/first paragraph for pages under review."""
import re, html, requests
UA = {"User-Agent": "Mozilla/5.0 (JSY SEO dashboard bot)"}
P = ["/blog/posts/puer-brew", "/blog/posts/white-tea-benefit", "/pages/tea-type-white-tea", "/blog/posts/black-tea-type",
     "/blog/posts/black-tea-benefit", "/categories/tea-bag", "/categories/festival-set", "/pages/jsy-loose-tea",
     "/blog/posts/tea-expired", "/blog/posts/puer-tea-brew", "/blog/posts/tea-type", "/blog/posts/puer-tea-benefit",
     "/blog/posts/jingsyuan", "/blog/posts/tea-cultivar", "/pages/jsy-tea-gift-box", "/"]
for p in P:
    try:
        t = requests.get("https://www.jsy-tea.com" + p, headers=UA, timeout=60).text
    except Exception as e:
        print(p, "ERR", e); continue
    g = lambda rx: html.unescape(re.sub(r"<[^>]+>", "", (re.search(rx, t, re.S | re.I) or [None, ""])[1])).strip()[:220]
    print("\n###", p)
    print("TITLE:", g(r"<title>(.*?)</title>"))
    print("DESC:", g(r'<meta name="description" content="([^"]*)"'))
    print("H1:", g(r"<h1[^>]*>(.*?)</h1>"))
    body = t.split("<h1", 1)[-1]
    ps = [html.unescape(re.sub(r"<[^>]+>|\s+", " ", x)).strip() for x in re.findall(r"<p[^>]*>(.*?)</p>", body, re.S)]
    ps = [x for x in ps if len(x) > 25][:2]
    print("P1:", " / ".join(ps)[:320])
    print("FAQ:", "FAQPage" in t, "| AIO-style Q count:", len(re.findall(r"<h[23][^>]*>[^<]*[？?]", body)), "| updated:", g(r'"dateModified"\s*:\s*"([^"]+)"'))
