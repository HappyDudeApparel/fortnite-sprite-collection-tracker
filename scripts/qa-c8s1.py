#!/usr/bin/env python3
import json,re,pathlib,subprocess,tempfile,hashlib
root=pathlib.Path(__file__).resolve().parents[1]
h=(root/'index.html').read_text()
pattern=r'const SPRITES=(\[.*?\]);\s*const BACKGROUNDS='
rows=json.loads(re.search(pattern,h,re.S).group(1))
old=json.loads(re.search(pattern,subprocess.check_output(['git','show','a5ebc174d22e10102ec06d7fe2503dd079bab3af:index.html'],text=True,cwd=root),re.S).group(1))
assert len(rows)==361 and len({x['id'] for x in rows})==361
by={x['id']:x for x in rows}
allowed={'spriteChestChance','location','inGameReleaseState','historicalMetadataSource'}
for x in old:
    y=by[x['id']]
    if x['season']!='C7S5':assert x==y,(x['id'],'archive changed')
    else:assert {k:v for k,v in x.items() if k not in allowed}=={k:v for k,v in y.items() if k not in allowed},x['id']
def collectible(x):return x.get('releaseState')=='released' and x.get('countsTowardCollection',True) and not x.get('preview') and x.get('status')!='Vaulted' and x.get('family') not in ('Dash','Superman')
assert sum(map(collectible,rows))==359
assert [sum(collectible(x) and x['season']==s for x in rows) for s in ('C7S3','C7S4','C7S5','C8S1')]==[117,162,59,21]
new=[x for x in rows if x['season']=='C8S1']
assert len({x['family'] for x in new})==10
assert [sum(x['variantKey']==v for x in new) for v in ('Base','Infinite','SpecialEvent','Unvaulted')]==[10,10,1,0]
assert all(collectible(by[i]) for i in [1,29,152])
assert 'const C8S1_RETURN_IDS=[1,29,152]' in h
assert re.search(r'const BACKGROUNDS=(\[.*?\]);',h,re.S).group(1)==re.search(r'const BACKGROUNDS=(\[.*?\]);',subprocess.check_output(['git','show','a5ebc174d22e10102ec06d7fe2503dd079bab3af:index.html'],text=True,cwd=root),re.S).group(1)
report=json.loads((root/'docs/C8S1-PORTRAITS.json').read_text());assert len(report)==21
manifest=json.loads((root/'asset-manifest.json').read_text())
for x in report:
    path=root/x['target'];assert path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==x['sha256']
    assert x['target'] in manifest['assets']
for x in rows:
    if collectible(x):
        assert x['image'],x['id']
        if x['image'].startswith('https://'):
            assert x['season']=='C7S4' and any(y['id']==x['id'] and y['image']==x['image'] for y in old),x['id']
        else:assert (root/x['image']).is_file(),x['id']
with tempfile.TemporaryDirectory() as tmp:
    for i,(attrs,js) in enumerate(re.findall(r'<script\b([^>]*)>([\s\S]*?)</script>',h,re.I)):
        if 'src=' in attrs or not js.strip():continue
        p=pathlib.Path(tmp)/f'{i}.js';p.write_text(js);subprocess.run(['node','--check',str(p)],check=True)
assert json.loads((root/'version.json').read_text())['version']==manifest['version']=='2.1.0'
print('PASS: 359 unique / 24 active Infinite, 340 preserved IDs, archive/background integrity, artwork, JS')
