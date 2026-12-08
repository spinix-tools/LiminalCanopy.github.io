from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert '3 組' in page.locator('#status').inner_text()
    assert page.locator('td.required').count()==1
    assert page.locator('td.possible').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['k']==3 and data['indexBase']==0
    page.locator('#a').fill('20,0\n10,0');assert page.locator('#save').is_disabled() and page.locator('#result').is_hidden()
    page.locator('#b').fill('10,0\n30,0');page.locator('#tol').fill('0.1');page.locator('#run').click()
    assert page.locator('td.excluded').count()==1 and page.locator('td.required').count()==2
    page.locator('#a').fill('<img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#status').get_attribute('class')=='error' and page.locator('#save').is_disabled()
    page.locator('#reset').click();assert '3 組' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not [x for x in requests if x.startswith(('http:','https:'))],(errors,requests)
    browser.close()
print('PASS: Chromium direct HTML, matrix, JSON download, stale result, invalid input, reset, 390px, no JS errors or HTTP requests')
