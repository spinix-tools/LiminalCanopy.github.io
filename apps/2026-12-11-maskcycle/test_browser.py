from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#risk').inner_text()=='1'
    assert page.locator('#count').inner_text()=='9'
    assert page.locator('#df').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#propose').click(); assert page.locator('.cell.new').count()==1
    page.locator('#cancel').click(); assert page.locator('.cell.new').count()==0
    page.locator('#propose').click(); page.locator('#apply').click()
    assert page.locator('#risk').inner_text()=='0'; assert page.locator('#count').inner_text()=='10'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['analysis']['count']==10 and data['analysis']['bridges']==[]
    page.locator('#sample').click(); page.locator('#propose').click(); page.locator('.cell').first.click(); assert page.locator('#apply').is_disabled()
    page.locator('#rows').select_option('12'); page.locator('#cols').select_option('12'); page.locator('#resize').click(); assert page.locator('.cell').count()==144
    page.locator('.cell').first.click(); assert page.locator('#risk').inner_text()=='1'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    page.locator('#sample').click(); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: inline HTML, sample, propose/cancel/apply, download, stale invalidation, 12x12, 390px, zero errors/network')
