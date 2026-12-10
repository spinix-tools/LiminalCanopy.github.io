from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['4','3','2','2']
    assert page.locator('.team').count()==4
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.select_option('#filter','edge');assert page.locator('.team').count()==2
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert len(data['teams'])==4 and data['teams'][2]['controls']['equal'] and not data['teams'][2]['edges']['equal']
    page.fill('#teams','broken');assert page.locator('#save').is_disabled() and page.locator('.team').count()==0
    page.click('#run');assert page.locator('#error').inner_text()
    page.click('#sample');assert page.locator('.team').count()==4
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, filter, JSON download, stale result, invalid input, reset, 390px, zero JS errors/HTTP requests')
