from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1100},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '13件' in page.locator('#baseText').inner_text()
    page.locator('#max').click(); assert '20件' in page.locator('#currentText').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    obj=json.loads(Path(d.value.path()).read_text()); assert obj['current']['peak']==20 and len(obj['sweep'])==90
    page.locator('#data').fill('bad'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '行目' in page.locator('#error').inner_text()
    page.locator('#sample').click();page.locator('#sectors').select_option('16');assert page.locator('#offset').get_attribute('max')=='22'
    page.locator('#sample').click();page.locator('#max').click();page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium: sample, max, download, invalidation, invalid input, sectors, mobile overflow; 0 JS errors / 0 HTTP requests')
