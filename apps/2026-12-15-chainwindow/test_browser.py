from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#coverage').inner_text()=='72/110'
    assert page.locator('#count').inner_text()=='2'
    assert page.locator('.next').count()==24
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['additional']==[49,97]
    page.fill('#records','9,4,50.8');assert not page.locator('#output').is_visible()
    page.fill('#n','10');page.fill('#span','4');page.click('#run');assert page.locator('#coverage').inner_text()=='4/10'
    page.fill('#records','0,4,50.8');page.click('#run');assert page.locator('#err').inner_text() and not page.locator('#output').is_visible()
    page.click('#reset');assert page.locator('#coverage').inner_text()=='72/110'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: initial, download, wrap-around, invalidation, error, reset, 390px, no JS error/network PASS')
