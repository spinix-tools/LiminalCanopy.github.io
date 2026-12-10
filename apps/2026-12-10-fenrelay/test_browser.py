from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['1','1','4','2']
    assert page.locator('.sq').count()==64
    page.select_option('#filter','diff'); assert page.locator('#rows button').count()==1
    assert 'd2d4' in page.locator('#detail').inner_text() and 'c2c4' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['counts']=={'same':1,'diff':1,'only':4,'near':2}
    page.fill('#a','<script>alert(1)</script>'); assert page.locator('#save').is_disabled(); page.click('#run'); assert page.locator('#err').inner_text(); assert page.locator('#output').is_hidden()
    page.click('#clear'); page.click('#run'); assert '少なくとも' in page.locator('#err').inner_text()
    page.click('#sample'); page.select_option('#filter','near'); assert page.locator('#rows button').count()==4
    page.locator('#rows button').last.click(); assert '別キー' in page.locator('#detail').inner_text()
    page.click('#sample'); page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors,errors; assert not requests,requests
    browser.close()
print('Chromium sample, filter, details, download, invalidation, error, reset, 390px, no HTTP/JS errors: PASS')
