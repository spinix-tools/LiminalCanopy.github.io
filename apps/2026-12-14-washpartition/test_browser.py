from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root = Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '105 分' in page.locator('#results').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(d.value.path().read_text());assert data['result']['count']==3 and data['result']['minutes']==105
    page.locator('#items').fill('不明|100|G|-');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '割り当て可能な衣類なし' in page.locator('#results').inner_text()
    page.locator('#items').fill('X|2|G|ZZ');page.locator('#run').click();assert '未知' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.locator('#items').fill('<img src=x onerror=alert(1)>|10|G|A');page.locator('#run').click();assert page.locator('#results img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML load, calculation, JSON download, invalidation, all-excluded, invalid input, text escaping, 390px, no page errors or external HTTP requests')
