from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['1 → 0','1 → 0','2']
    assert page.locator('#rows tr').count()==9
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','issues'); assert page.locator('#rows tr').count()==2
    page.select_option('#filter','changed'); assert page.locator('#rows tr').count()==2
    with page.expect_download() as d: page.click('#save')
    r=json.loads(Path(d.value.path()).read_text());assert len(r['atoms'])==9 and sum(x['changed'] for x in r['atoms'])==2
    page.fill('#after','bad'); assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#status').get_attribute('class')=='error'
    page.click('#sample');page.fill('#after','<img src=x onerror=alert(1)>,*,*,[]');page.click('#run');assert page.locator('#rows img').count()==0
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML, filter, JSON, input invalidation, invalid row, escaped labels, 390px, no JS errors/HTTP requests.')
