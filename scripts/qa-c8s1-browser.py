from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width,height in [(360,800),(390,844),(844,390),(768,1024),(1024,768),(1440,900),(1920,1080)]:
        page=browser.new_page(viewport={'width':width,'height':height})
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto('http://127.0.0.1:8765/',wait_until='domcontentloaded')
        page.wait_for_function("typeof ACTIVE !== 'undefined' && currentSeason === 'C8S1'")
        assert page.evaluate("countable().length")==24
        assert page.evaluate("SPRITES.filter(isCollectible).length")==359
        for season,count in [('C7S3',117),('C7S4',162),('C7S5',59),('C8S1',24)]:
            page.locator('[data-season="'+season+'"]').click()
            assert page.evaluate('countable().length')==count
        page.evaluate("setSmallLevel(byId(1),5);setSmallLevel(byId(562),5)")
        page.locator('[data-season="C7S3"]').click()
        assert page.evaluate('isMastered(byId(1))')
        page.locator('[data-season="C8S1"]').click()
        assert page.evaluate('isMastered(byId(562))')
        assert page.evaluate("Promise.all(SPRITES.filter(s=>s.season==='C8S1').map(s=>{let i=new Image();i.src=s.image;return i.decode().then(()=>i.naturalWidth===512)})).then(a=>a.every(Boolean))")
        page.locator('[data-tab="locker"]').click()
        assert page.evaluate("lockerSpritesForFamily('Nox').length") == 3
        assert not errors,errors
        page.close()
    browser.close()
print('PASS: seven responsive viewports, archives, shared ownership, portrait decode, Locker')
