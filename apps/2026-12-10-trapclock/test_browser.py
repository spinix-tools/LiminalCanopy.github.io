from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#rows tr').count()==4
    assert 'Unresolved' in page.locator('#pair').inner_text()
    page.select_option('#second','2');assert '1 before 2' in page.locator('#pair').inner_text()
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['comparison']['second']==3 and data['comparison']['delta'][0]>0
    page.fill('#a','0,0,0\n0,1,0');assert page.locator('#output').is_hidden();page.click('#run');assert 'No feasible model' in page.locator('#status').inner_text()
    page.fill('#a','0,0,-2');page.click('#run');assert 'Out of range' in page.locator('#status').inner_text()
    page.click('#reset');assert page.locator('#rows tr').count()==4
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('Chromium: direct HTML loading, initial audit, comparison, JSON download, invalidation, contradictory and invalid inputs, reset, 390px layout passed; 0 JS errors, 0 external HTTP requests.')
