from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#finite').inner_text()=='0' and page.locator('#repeat').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#suggest button').first.click();assert page.locator('#repeat').inner_text()=='0'
    page.locator('#undo').click();assert page.locator('#repeat').inner_text()=='2'
    page.locator('#lockMode').check();page.locator('#board button').nth(27).click();assert page.locator('#draft').input_value().endswith('a')
    assert page.locator('#suggest button').count()==0
    page.locator('#undo').click();assert page.locator('#suggest button').count()>0
    page.locator('#wrapH').uncheck();page.locator('#wrapV').uncheck();assert page.locator('#repeat').inner_text()=='0'
    page.locator('#sample').click()
    with page.expect_download() as info:page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text());assert data['repeat']['score']==2 and data['candidates'][0]['score']==0
    page.locator('#draft').fill('01\n0');assert page.locator('#save').is_disabled() and page.locator('#board button').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, apply, undo, lock, repeat toggles, export, invalid input, mobile; JS errors 0, HTTP requests 0')
    browser.close()
