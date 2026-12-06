import json,pathlib,re,subprocess,tempfile
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
h=(root/'index.html').read_text()
old=subprocess.check_output(['git','show','448ec982b9e2fd762cc07d3916fe5c578ca0a78b:index.html'],cwd=root,text=True)
for key in ['SPRITES','BACKGROUNDS']:
    pattern=r'const '+key+r'=(\[.*?\]);'
    assert re.search(pattern,h,re.S).group(1)==re.search(pattern,old,re.S).group(1),key
assert h[h.index('async function drawFeatured'):h.index('function exportDrawCardBase')]==old[old.index('async function drawFeatured'):old.index('function exportDrawCardBase')],'calibrated renderer altered'
assert 'vaultLiveFloorGlow' not in (root/'assets/ui/locker-vault.js').read_text()
for file in ['locker-vault.js','v211-art-normalization.js']:
    subprocess.run(['node','--check',str(root/'assets/ui'/file)],check=True)
with tempfile.TemporaryDirectory() as d:
    for i,(attrs,code) in enumerate(re.findall(r'<script\b([^>]*)>([\s\S]*?)</script>',h,re.I)):
        if 'src=' in attrs or not code.strip():continue
        f=pathlib.Path(d)/f'{i}.js';f.write_text(code);subprocess.run(['node','--check',str(f)],check=True)
out=root/'qa-v211';out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch()
    for w,hh in [(320,640),(390,844),(844,390),(768,1024),(1440,900)]:
        page=browser.new_page(viewport={'width':w,'height':hh},reduced_motion='reduce')
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto('http://127.0.0.1:8765/',wait_until='domcontentloaded')
        page.wait_for_function("typeof ACTIVE!=='undefined'&&currentSeason==='C8S1'")
        assert page.evaluate('countable().length')==24
        page.evaluate("setSmallLevel(byId(29),5);setSmallLevel(byId(566),3)")
        page.wait_for_function("document.querySelector('#familyRows img[data-scl-art-normalized]')")
        geometry=page.evaluate("""()=>[...document.querySelectorAll('#familyRows .spriteCell:has(>.spriteLevelBars)')].map(c=>{let i=c.querySelector('img'),b=c.querySelector('.spriteLevelBars');return {gap:b.offsetTop-i.offsetTop-i.offsetHeight,bars:b.children.length}})""")
        assert all(x['gap']>=0 and x['bars']==5 for x in geometry),geometry
        page.screenshot(path=str(out/f'infinite-{w}.png'),full_page=True)
        for season,count in [('C7S3',117),('C7S4',162),('C7S5',59),('C8S1',24)]:
            page.locator('[data-season="'+season+'"]').click()
            assert page.evaluate('countable().length')==count
        page.locator('[data-tab="locker"]').click()
        page.wait_for_selector('#lockerFeatureStage canvas.featuredCardCanvas',state='visible')
        assert page.locator('.vaultLiveFloorGlow,.vaultLiveScene').count()==0
        tabs=page.locator('#sclHeader .sclNavigation .tab').evaluate_all("(els)=>els.map(x=>({y:x.getBoundingClientRect().top,w:x.getBoundingClientRect().width}))")
        assert len(tabs)==5 and max(x['y'] for x in tabs)-min(x['y'] for x in tabs)<2,tabs
        assert all(x['w']>=43 for x in tabs),tabs
        page.evaluate("applySelectedSprite(1);setBackgroundIndex(8)")
        page.wait_for_function("document.querySelector('#lockerFeatureStage .featuredCardCanvas').__scene?.bgIndex===8")
        geom=page.locator('#lockerFeatureStage').evaluate("""e=>{const c=e.querySelector('canvas.featuredCardCanvas'),a=e.getBoundingClientRect(),b=c.getBoundingClientRect();return {ratio:a.width/a.height,y:(a.top-b.top)/(b.width/1600)}}""")
        assert abs(geom['ratio']-1600/917)<.06 and abs(geom['y']-165)<3,geom
        page.screenshot(path=str(out/f'locker-tube-{w}.png'),full_page=True)
        page.evaluate("setBackgroundIndex(4)")
        page.wait_for_function("document.querySelector('#lockerFeatureStage .featuredCardCanvas').__scene?.bgIndex===4")
        page.screenshot(path=str(out/f'locker-pad-{w}.png'),full_page=True)
        assert page.evaluate("isMastered(byId(29)) && levelOf(byId(566))===3")
        assert not errors,errors
        page.close()
    page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce')
    page.goto('http://127.0.0.1:8765/',wait_until='domcontentloaded')
    page.locator('[data-tab="locker"]').click()
    results=page.evaluate("""async()=>{const result=[];for(let i=0;i<BACKGROUNDS.length;i++){const c=await featuredCardSnapshot(1,true,i,'clean');const s=c.__scene;const o=BACKGROUNDS[i].overrides;const scale=Math.max(1600/BACKGROUNDS[i].width,917/BACKGROUNDS[i].height)*(Number(o.zoom)||1);const heroW=Math.max(220,Math.min(390,Number(o.heroWidth)*scale*.94));result.push({i,name:BACKGROUNDS[i].title,ok:s.padX===800&&Math.abs(s.padY-(165+917*.81))<.01&&Math.abs(s.heroW-heroW)<.01&&Math.abs(s.heroY+s.heroH-(s.padY-(Number(o.hover)||134)))<.01});}return result}""")
    assert len(results)==58 and all(x['ok'] for x in results),results
    (out/'background-geometry.json').write_text(json.dumps(results,indent=2))
    page.close();browser.close()
print('PASS: original data and renderer unchanged; all 58 calibration geometries; five responsive viewports; ownership; meters; nav; no substitute ring')
