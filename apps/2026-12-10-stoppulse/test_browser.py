from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#error').inner_text()=='0.3333'
    assert page.locator('#total').inner_text()=='7'
    assert page.locator('#naive').inner_text()=='不成立'
    assert page.locator('#rows tr').count()==6
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['ticks']==[4,6,8,10,12,14]
    page.locator('#cap').fill('11');assert page.locator('#result').is_hidden()
    page.locator('#solve').click();assert '成立しません' in page.locator('#status').inner_text()
    page.locator('#tick').fill('0.0005');page.locator('#solve').click();assert '1ms' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#result').is_visible()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: direct HTML, sample, download, invalidation, impossible, invalid tick, reset, 390px, no JS errors or HTTP requests: PASS')
