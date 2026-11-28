from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '10 / 11' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['result']['cost']==11 and data['result']['score']==13
    page.locator('#budget').fill('0'); assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert '3 / 11' in page.locator('#result').inner_text()
    page.locator('#model').fill('{bad'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#export').is_disabled()
    page.locator('#reset').click(); assert '10 / 11' in page.locator('#result').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: sample, download contents, budget zero, invalid JSON, stale invalidation, reset, 390px, no JS errors or HTTP requests')
