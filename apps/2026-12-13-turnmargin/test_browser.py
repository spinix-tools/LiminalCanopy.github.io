from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#risk').inner_text()=='0回'
    assert page.locator('.page').count()==9
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#extra').fill('0'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#risk').inner_text()=='2回'
    page.locator('#reset').click(); assert page.locator('#risk').inner_text()=='0回'
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(info.value.path().read_text()); assert data['best']['risk']==0 and len(data['best']['pages'])==5
    page.locator('#rests').fill('<img src=x onerror=alert(1)>');page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click();page.locator('#mode').select_option('single');page.locator('#run').click();assert page.locator('#risk').inner_text()!='0回'
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, recalc/reset, JSON download, invalid input, mode switch, 390px layout, zero JS errors/HTTP requests')
