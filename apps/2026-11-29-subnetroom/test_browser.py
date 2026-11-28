from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '10.20.0.224/27' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['inplace']['moves'][0]['to']=='10.20.0.224/27'
    page.locator('#rows').fill('office,10.20.0.0/26,move\nlab,10.20.0.64/27,fixed')
    assert page.locator('#export').is_disabled() and page.locator('#result').inner_text()==''
    page.locator('#run').click();assert '移設禁止の区画と重複' in page.locator('#result').inner_text();assert '10.20.0.128/25' in page.locator('#result').inner_text()
    page.locator('#parent').fill('10.0.0.1/24');page.locator('#run').click();assert '整列' in page.locator('#error').inner_text();assert page.locator('#export').is_disabled()
    page.locator('#reset').click();assert page.locator('#export').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: inline HTML, relocation, fixed blocker, alternative, JSON, invalidation, reset, mobile, zero JS errors/HTTP requests passed')
