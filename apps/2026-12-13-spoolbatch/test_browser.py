from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((base/'index.html').read_text(),wait_until='load')
    assert page.locator('#safeCount').inner_text()=='4 / 5'
    assert page.locator('#bestCount').inner_text()=='5 / 5'
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['safe']['count']==4 and data['best']['count']==5
    page.locator('#jobs').fill('J,1,2'); assert page.locator('#save').is_disabled() and page.locator('#results').is_hidden()
    page.locator('#run').click(); assert page.locator('#safeCount').inner_text()=='1 / 1'
    page.locator('#jobs').fill('J,2,1');page.locator('#run').click();assert page.locator('#save').is_disabled() and '不正' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#safeCount').inner_text()=='4 / 5'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not requests,requests
    browser.close()
print('PASS: HTML direct sample, download, edit, invalid, reset, mobile 390px, zero JS errors or external HTTP requests')
