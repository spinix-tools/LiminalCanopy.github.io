from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.stat').inner_text()=='1'
    assert page.get_by_text('新規衝突 / sid',exact=True).count()==1
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert len(data['afterPairs'])==1 and len(data['beforePairs'])==0
    page.locator('#after').fill('id=value | example.test | domain | / | secure');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '不正' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('.stat').inner_text()=='1'
    page.locator('#after').fill(page.locator('#before').input_value());page.locator('#run').click();assert page.locator('.stat').inner_text()=='0'
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, JSON download, invalidation, rejection, reset, zero changes, 390px, no JS errors or HTTP requests passed')
    browser.close()
