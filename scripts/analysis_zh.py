import re, requests
UA = {"User-Agent": "Mozilla/5.0 (JSY SEO dashboard bot)"}
for p in ["/products/tie-guan-yin-300g", "/products/healing-tea-bag-box", "/en/products/tie-guan-yin-300g", "/pages/tea-type-white-tea", "/zh-hant/pages/tea-type-white-tea", "/th/pages/tea-type-white-tea", "/categories/6-type-of-tea"]:
    t = requests.get("https://www.jsy-tea.com" + p, headers=UA, timeout=60).text
    print("###", p, [m[:150] for m in re.findall(r"<title[^>]*>.*?</title>", t, re.S)][:2], re.findall(r'og:title" content="([^"]*)"', t)[:1], re.findall(r'name="description" content="([^"]{0,60})', t)[:1])
