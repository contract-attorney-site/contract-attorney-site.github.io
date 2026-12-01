#!/usr/bin/env python3
"""Idempotent. Run in repo root: python3 tools/add_schema.py
Adds JSON-LD only where missing: jadid/index.html (CollectionPage+Breadcrumb),
contract-templates-ar|en/index.html (ItemList built from the cards that have a detail page).
Insert-only: never rewrites other content, safe next to other agents' edits."""
import re,json,html,os
B="https://contract-attorney-site.github.io"
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':'))+'</script>'
def put(path,block):
    h=open(path,encoding='utf8').read()
    if block.split('"@type":"')[1].split('"')[0] in "".join(re.findall(r'ld\+json">(.*?)</script>',h,flags=re.S)) : return print("skip",path)
    open(path,'w',encoding='utf8').write(h.replace('</head>',block+'\n</head>',1)); print("patched",path)
p='jadid/index.html'
if os.path.exists(p):
    h=open(p,encoding='utf8').read()
    items=re.findall(r'<div class="item">\s*<b>\s*<a href="([^"]+)">([^<]+)</a>',h)
    lst={"@context":"https://schema.org","@type":"CollectionPage","name":"جديد الموقع","inLanguage":"ar","url":B+"/jadid/","isPartOf":{"@type":"WebSite","name":"محامي عقود","url":B+"/"},"mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":html.unescape(n),"url":u} for i,(u,n) in enumerate(items)]}}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"الرئيسية","item":B+"/"},{"@type":"ListItem","position":2,"name":"جديد الموقع","item":B+"/jadid/"}]}
    put(p,ld(lst)+ld(bc))
for d,lang,name in [('contract-templates-ar','ar','متجر نماذج العقود العربية'),('contract-templates-en','en','Contract Templates Store')]:
    p=d+'/index.html'
    if not os.path.exists(p): continue
    h=open(p,encoding='utf8').read(); els=[]
    for a in re.findall(r'<article class="card".*?</article>',h,flags=re.S):
        t=html.unescape(re.search(r'<h3>(.*?)</h3>',a).group(1))
        det=[x for x in re.findall(r'href="([^"]+)"',a) if x.endswith('.html') and not x.startswith('http')]
        if det: els.append((t,f"{B}/{d}/{det[0]}"))
    il={"@context":"https://schema.org","@type":"ItemList","name":name,"inLanguage":lang,"numberOfItems":len(els),"itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"url":u} for i,(t,u) in enumerate(els)]}
    put(p,ld(il))
