#!/usr/bin/env python3
"""Run in repo root. Adds store product pages (contract-templates-ar/en/*.html linked from the store index) missing from sitemap.xml. Insert-only, idempotent, checks files exist."""
import re,os
B="https://contract-attorney-site.github.io"
sm=open('sitemap.xml',encoding='utf8').read(); add=[]
for d in ('ar','en'):
    dd=f'contract-templates-{d}'
    idx=open(f'{dd}/index.html',encoding='utf8').read()
    for f in sorted(set(re.findall(r'href="([a-z0-9-]+\.html)"',idx))):
        u=f'{B}/{dd}/{f}'
        if f!='index.html' and os.path.exists(f'{dd}/{f}') and u not in sm: add.append(u)
if add:
    blk=''.join(f'<url><loc>{u}</loc><changefreq>monthly</changefreq><priority>0.6</priority></url>\n' for u in add)
    open('sitemap.xml','w',encoding='utf8').write(sm.replace('</urlset>',blk+'</urlset>'))
print("added",len(add))
