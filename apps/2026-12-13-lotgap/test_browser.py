from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((base/'index.html').read_text(),wait_until='load')
    assert page.locator('#stats strong').all_text_contents()==['2','4','3']
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    result=json.loads(Path(dl.value.path()).read_text());assert result['counts']=={'C':2,'P':4,'N':3}
    page.locator('#seed').fill('PACK-3');assert page.locator('#save').is_disabled()
    page.locator('#direction').select_option('backward');page.locator('#run').click()
    assert page.locator('#stats strong').all_text_contents()==['1','4','4']
    page.locator('#edges').fill('A,B,C\nA,B,P');page.locator('#run').click();assert page.locator('#save').is_disabled();assert '重複' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not requests,requests
    browser.close()
print('Chromium: sample, download, reverse, stale result, invalid input, reset, 390px, no JS exceptions or HTTP requests: PASS')
