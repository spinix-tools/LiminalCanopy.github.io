from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '19.1%' in page.locator('#summary').inner_text()
    assert page.locator('tbody tr').count()==6
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    report=json.loads(Path(d.value.path()).read_text());assert report['optimal']['total']==1310
    page.fill('#layers','1 1');assert page.locator('#save').is_disabled();page.click('#run');assert '重複' in page.locator('#error').inner_text()
    page.click('#sample');assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium: sample, download, invalidation, invalid input, reset, mobile width; no JS errors/HTTP requests')
