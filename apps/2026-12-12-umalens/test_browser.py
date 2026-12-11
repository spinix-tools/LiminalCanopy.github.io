from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics').inner_text().find('2人')>=0
    assert page.locator('#standings tr').count()==4
    assert page.locator('#standings tr').filter(has_text='B').inner_text().find('通過')>=0
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl:
        page.locator('#export').click()
    data=json.loads(Path(dl.value.path()).read_text())
    assert data['changed']==2 and data['totalA']==data['totalB']==0 and data['scale']==12
    page.locator('#games').fill('1,A,1,A,2,C,3,D,4')
    assert page.locator('#results').is_hidden() and page.locator('#export').is_disabled()
    page.locator('#run').click(); assert '重複' in page.locator('#status').inner_text()
    page.locator('#sample').click(); assert page.locator('#results').is_visible()
    page.locator('#tieA').select_option('split');page.locator('#run').click()
    assert '0人' in page.locator('#metrics').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium set_content, initial comparison, JSON download, invalid input, invalidation, rule change, reset, 390px layout, zero page errors / HTTP requests')
