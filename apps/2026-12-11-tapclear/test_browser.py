from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['0','2','2','0']
    assert page.locator('#rows tr').count()==4
    page.select_option('#filter','bad');assert page.locator('#rows tr').count()==2
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text());assert data['unit']=='0.01 CSS px' and len(data['rows'])==4
    page.fill('#after','invalid');assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#error').inner_text()
    page.click('#sample');assert page.locator('#results').is_visible();page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: HTML direct load, initial results, filter, JSON download, invalidation, reset, 390px layout; 0 JS errors / HTTP requests')
