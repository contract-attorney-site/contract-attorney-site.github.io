#!/usr/bin/env python3
"""Read-only site audit: python3 audit.py  -> prints problems. Free, stdlib only."""
import re,sys,urllib.request,urllib.parse,concurrent.futures as cf
B="https://contract-attorney-site.github.io"
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"audit"}),timeout=20)
        return r.status,r.read().decode("utf8","ignore")
    except urllib.error.HTTPError as e: return e.code,""
    except Exception as e: return 0,""
s,sm=get(B+"/sitemap.xml"); urls=re.findall(r"<loc>([^<]+)</loc>",sm)
print("sitemap urls",len(urls))
pages={}
def one(u): return u,get(u)
with cf.ThreadPoolExecutor(8) as ex:
    for u,(st,h) in ex.map(one,urls): pages[u]=(st,h)
links=set(); probs=[]
for u,(st,h) in pages.items():
    if st!=200: probs.append((u,"status %s"%st)); continue
    for k,rx in [("title",r"<title>[^<]+"),("desc",r'name="description"'),("canonical",r'rel="canonical"'),("h1",r"<h1")]:
        if not re.search(rx,h): probs.append((u,"missing "+k))
    for m in re.findall(r"<img(?![^>]*\balt=)[^>]*>",h): probs.append((u,"img without alt"))
    if 'lang="ar"' not in h and 'lang="en"' not in h: probs.append((u,"no lang"))
    for l in re.findall(r'href="([^"#]+)"',h):
        a=urllib.parse.urljoin(u,l)
        if a.startswith(B): links.add(a)
    if "ld+json" not in h: probs.append((u,"no JSON-LD"))
bad=[]
def chk(a):
    st,_=get(a); return a,st
with cf.ThreadPoolExecutor(8) as ex:
    for a,st in ex.map(chk,sorted(links-set(urls))):
        if st!=200: bad.append((a,st))
for p in probs: print("PROB",*p)
for b in bad: print("BROKEN",*b)
print("done: %d problems, %d broken internal links"%(len(probs),len(bad)))
