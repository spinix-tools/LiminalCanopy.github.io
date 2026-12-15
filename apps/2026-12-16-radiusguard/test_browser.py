from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '66.67%' in page.locator('#status').inner_text()
    assert page.locator('.shape').count()==6
    with page.expect_download() as d: page.locator('#save').click()
    assert '66.666666px' in Path(d.value.path()).read_text()
    with page.expect_download() as d: page.locator('#report').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['repaired'][0]==[16,16]
    page.locator('#l1').check();assert '固定角だけ' in page.locator('#status').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#sizes').fill('oops');assert page.locator('#report').is_disabled();assert page.locator('.shape').count()==0
    page.locator('#reset').click();assert '66.67%' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    print('PASS: HTML direct load, initial render, CSS and JSON download, locks, invalid input, reset, 390px layout, 0 JS errors / HTTP requests')
    browser.close()
