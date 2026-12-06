#!/usr/bin/env python3
"""Import original per-form Fortnite.GG portraits, never generated substitutes."""
import hashlib, io, json, pathlib, re, urllib.request, urllib.parse, html
from PIL import Image
from bs4 import BeautifulSoup
ROOT=pathlib.Path(__file__).resolve().parents[1]
def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0","Accept":"*/*"})
    with urllib.request.urlopen(req,timeout=45) as res:return res.read()
def canonical(s):return re.sub(r'[^a-z0-9]','',s.lower())
data=json.loads((ROOT/'docs/C8S1-SOURCE-PLAN.json').read_text())
report=[]
for e in data['entries']:
    page=e['page']; name=e['name']
    urls=[]
    try:
        soup=BeautifulSoup(fetch(page),'html.parser')
        title=soup.find('h1')
        if not title or canonical(title.get_text())!=canonical(name):raise ValueError('name mismatch')
        for img in soup.find_all('img'):
            if canonical(img.get('alt',''))==canonical(name):
                for field in ('src','data-src'):
                    u=img.get(field,'')
                    if '/sprites/icons/' in u and '.webp' in u:urls.append(urllib.parse.urljoin(page,u))
        for meta in soup.find_all('meta',property='og:image'):
            u=meta.get('content','')
            if '/sprites/icons/' in u and '.webp' in u:urls.append(urllib.parse.urljoin(page,u))
    except Exception as exc: print('Direct source fallback',page,exc)
    if not urls:
        raw=fetch('https://r.jina.ai/'+page).decode()
        for alt,u in re.findall(r'!\[Image(?:\s*\d*)?:\s*([^\]]+)\]\((https://fortnite\.gg/img/x/sprites/icons/[^)]+\.webp)\)',raw):
            if canonical(alt)==canonical(name):urls.append(u)
    urls=list(dict.fromkeys(urls))
    if len(urls)!=1:raise RuntimeError((name,'unambiguous exact portrait required',urls))
    u=urls[0]
    if not u.startswith('https://fortnite.gg/img/x/sprites/icons/'):raise ValueError(u)
    payload=fetch(u)
    assert payload[:4]==b'RIFF' and payload[8:12]==b'WEBP' and len(payload)>4000,(name,u)
    pic=Image.open(io.BytesIO(payload));pic.load()
    assert pic.size==(512,512) and 'A' in pic.getbands() and pic.getbbox(),(name,pic.size,pic.mode)
    target=ROOT/e['target'];target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(payload)
    report.append(dict(e,source=u,sha256=hashlib.sha256(payload).hexdigest(),dimensions=list(pic.size),bytes=len(payload)))
assert len(report)==21 and len({r['sha256'] for r in report})==21
(ROOT/'docs/C8S1-PORTRAITS.json').write_text(json.dumps(report,indent=2)+'\n')
p=ROOT/'index.html'
s=p.read_text();assert s.count('Source portrait import required before release')==21
p.write_text(s.replace('Source portrait import required before release','authentic individual 512x512 source WebP hosted locally'))
print('PASS: all 21 exact named source WebPs stored locally')
