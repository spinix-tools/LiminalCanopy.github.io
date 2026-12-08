from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric').count()==1
    print('Initial best:',page.locator('.metric').inner_text())
    print(page.locator('table').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#choice',index=1)
    assert page.locator('#detail svg').count()==1
    with page.expect_download() as info: page.click('#save')
    result=json.loads(Path(info.value.path()).read_text()); assert result['selected']==1 and len(result['rows'])==4
    page.fill('#obs','');assert page.locator('#save').is_disabled(); page.click('#run');assert '0.00%' in page.locator('.metric').inner_text()
    page.fill('#w','0');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#reset');page.fill('#cams','<img src=x onerror=alert(1)>,4.5,0,2.4');page.click('#run');assert page.locator('table img').count()==0
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: direct HTML, candidate switch, JSON, invalidation, empty obstacles, invalid input, escaped text, reset, 390px, no page errors or HTTP requests: PASS')
    browser.close()
