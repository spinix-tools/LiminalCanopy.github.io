from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('.candidate').count()==2
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#cross').select_option('5-2');assert page.locator('.candidate h3').inner_text()=='A2 → B1'
    with page.expect_download() as info: page.locator('#save').click()
    result=json.loads(Path(info.value.path()).read_text());assert result['groups'][0]['server']=='A2' and result['crossFilter']=='5-2'
    page.locator('#cross').select_option('0-5');assert '矛盾' in page.locator('#result').inner_text()
    page.locator('#dec').uncheck();assert page.locator('.candidate h3').inner_text()=='A1 → B1'
    page.locator('#s').select_option('B2');assert page.locator('#r').input_value()=='A1'
    page.locator('#a').fill('11');assert page.locator('#save').is_disabled() and page.locator('.candidate').count()==0
    page.locator('#reset').click();assert page.locator('.candidate').count()==2
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: initial, filter, download, contradiction, normal game, initial-team change, invalidation, reset, 390px, no errors/HTTP — PASS')
    browser.close()
