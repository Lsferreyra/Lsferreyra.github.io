#!/usr/bin/env python3
"""Check generated links, images, language, headings and portable preview navigation targets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from collections import Counter
import sys
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=[]; self.routes=[]; self.h1=0; self.lang=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='h1': self.h1+=1
        if tag=='html': self.lang=a.get('lang')
        if 'id' in a: self.ids.append(a['id'])
        if 'data-page' in a: self.routes.append(a['data-page'])
        for k in ('href','src'):
            if k in a: self.links.append(a[k])
root=Path(__file__).resolve().parents[1]
count=0
for f in root.glob('*.html'):
    if f.name=='ludoteca-proyecto-2025.html' or (len(sys.argv)>1 and f.resolve()==Path(sys.argv[1]).resolve()): continue
    p=Page();p.feed(f.read_text())
    assert p.lang=='es' and p.h1==1, f
    assert not [i for i,c in Counter(p.ids).items() if c>1], f
    for link in p.links:
        u=urlparse(link)
        if u.scheme: continue
        if u.path:
            assert (f.parent/u.path).exists(), (f,link)
        elif u.fragment:
            assert u.fragment in p.ids,(f,link)
    count+=1
if len(sys.argv)>1:
    f=Path(sys.argv[1]); p=Page();p.feed(f.read_text())
    assert p.lang=='es' and p.h1==count and len(p.routes)==count
    assert not [i for i,c in Counter(p.ids).items() if c>1]
    assert len(p.routes)==len(set(p.routes))
    for link in p.links:
        u=urlparse(link)
        assert u.scheme or u.fragment in p.routes+p.ids or (u.path and (root/u.path).exists()), link
print(f'{count} páginas: estructura y enlaces correctos.')
