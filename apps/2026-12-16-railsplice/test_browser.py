from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '885' in page.locator('#status').inner_text() and '許容内 5' in page.locator('#status').inner_text()
    assert '許容内' in page.locator('#detail').inner_text()
    page.select_option('#choice','1')
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text()); assert data['selected']==1 and data['result']['matched']==5
    page.fill('#x','1000'); assert page.locator('#save').is_disabled()
    page.click('#run'); assert '許容内 0' in page.locator('#status').inner_text()
    page.fill('#parts','bad');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#reset'); assert '許容内 5' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: initial, selection, JSON download, stale result, no match, invalid input, reset, 390px, JS errors/HTTP requests 0')
