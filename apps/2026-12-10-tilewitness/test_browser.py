from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert '枚数制約内' in page.locator('#result').inner_text()
    assert page.locator('.tile').count()==34
    assert page.locator('.tile.bad').count()==0
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.click('#badExample');assert page.locator('.tile.bad').count()==1
    page.fill('#Smeld','789m@E:99');assert page.locator('#save').is_disabled()
    page.click('#run');assert '暫定値' in page.locator('#result').inner_text()
    page.click('#example')
    with page.expect_download() as info: page.click('#save')
    import json
    saved=json.loads(Path(info.value.path()).read_text());assert saved['result']['over']==0 and len(saved['result']['claimed'])==2
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    page.click('#clear');assert page.locator('.metric b').first.inner_text()=='0'
    assert not errors and not requests,(errors,requests)
    b.close();print('Chromium: sample, overcount, reference error, invalidation, JSON, mobile, clear passed; 0 page errors / external HTTP requests')
