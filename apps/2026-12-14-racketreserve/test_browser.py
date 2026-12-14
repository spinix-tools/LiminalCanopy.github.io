from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '探索完了' in page.locator('#status').inner_text()
    assert page.locator('#stats strong').all_text_contents()==['3/3件','3/3件','0件']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(dl.value.path().read_text()); assert data['best']['opened']==0
    page.fill('#stock','R,P,5,0'); assert page.locator('#save').is_disabled()
    page.fill('#jobs','J,P,3,P,3'); page.click('#run');assert '0/1件' in page.locator('#stats').inner_text()
    page.fill('#stock','bad');page.click('#run');assert '入力エラー' in page.locator('#status').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser: sample, download, input invalidation, infeasible, invalid, reset, 390px, no network/errors PASS')
