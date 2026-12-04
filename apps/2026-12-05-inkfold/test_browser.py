from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '3 → 2' in page.locator('#summary').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text());assert data['baselineCost']==5400 and data['optimalCost']==4200
    page.select_option('#binding','right');assert page.locator('#result').is_hidden()
    page.click('#run');assert page.locator('#result').is_visible()
    page.fill('#gaps','');page.click('#run');assert '許可位置' in page.locator('#status').inner_text()
    page.fill('#colors','<img src=x>');page.click('#run');assert page.locator('img').count()==0 and page.locator('#result').is_hidden()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, download, invalidation, right binding, invalid input, 390px, no network/errors: PASS')
