from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#out').is_visible()
    print(page.locator('#metrics').inner_text(),page.locator('#selection').inner_text(),page.locator('#gaps').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    report=json.loads(Path(d.value.path()).read_text());assert report['result']['cost']<=1400
    page.fill('#budget','0');assert page.locator('#save').is_disabled();assert page.locator('#out').is_hidden()
    page.click('#run');assert '0 円' in page.locator('#metrics').inner_text()
    page.fill('#target','13');page.click('#run');assert page.locator('#save').is_disabled();assert page.locator('#status').get_attribute('class')=='error'
    page.click('#sample');assert page.locator('#out').is_visible()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium set_content, JSON download, invalidation, validation, reset, 390px, no HTTP/JS errors PASS')
    browser.close()
