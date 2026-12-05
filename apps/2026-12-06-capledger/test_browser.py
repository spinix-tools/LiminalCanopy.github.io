from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#coverage').inner_text()=='6 / 6'
    assert page.locator('#cost').inner_text()=='2,800'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#budget').fill('1900'); assert page.locator('#results').is_hidden(); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#coverage').inner_text()=='5 / 6'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['result']['best']['filled']==5
    page.locator('#budget').fill('-1');page.locator('#run').click();assert page.locator('#results').is_hidden();assert page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#coverage').inner_text()=='6 / 6'
    page.locator('#demand').fill('<img src=x onerror=alert(1)>\tx\t1');page.locator('#stock').fill('x\t1');page.locator('#kits').fill('');page.locator('#run').click();assert page.locator('#allocation img').count()==0;assert page.locator('#coverage').inner_text()=='1 / 1'
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, budget, invalidation, JSON download, invalid input, reset, literal HTML, mobile width, zero external HTTP and JS errors')
