from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert '3 / 4' in page.locator('#stats').inner_text()
    assert '20 / 23' in page.locator('#stats').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#pad').fill('1'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '2 / 4' in page.locator('#stats').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    obj=json.loads(Path(d.value.path()).read_text()); assert obj['out']['count']==2
    page.locator('#pad').fill('bad'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#result').is_hidden()
    page.locator('#sample').click(); page.locator('#cues').fill('5,12,1,1,<img src=x onerror=alert(1)>'); page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    browser.close()
print('Chromium sample, padding, invalidation, JSON, invalid input, HTML injection, mobile width, no network/JS errors: PASS')
