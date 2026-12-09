from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '計算完了' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text())
    print('sample:',data['optimal'],data['manual'])
    assert data['optimal']['lostWeight'] < data['manual']['lostWeight']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.fill('#budget','0'); assert page.locator('#save').is_disabled()
    page.fill('#manual','');page.click('#run');assert '交換なし' in page.locator('#result').inner_text()
    page.fill('#holds','A A');page.click('#run');assert page.locator('#save').is_disabled();assert '重複' in page.locator('#status').inner_text()
    page.click('#reset');assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, JSON, invalidation, zero, invalid, reset, mobile, no page errors or HTTP requests PASS')
