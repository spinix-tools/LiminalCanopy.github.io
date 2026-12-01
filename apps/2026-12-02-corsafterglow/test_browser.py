from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#diffs').inner_text()=='1'
    assert page.locator('#stale').inner_text()=='1'
    assert page.locator('#blocked').inner_text()=='1'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#filter').check(); assert page.locator('#rows tr').count()==1
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert len(data['rows'])==7 and data['rows'][2]['stale']
    page.locator('#short').click(); assert page.locator('#diffs').inner_text()=='0'
    page.locator('#events').fill('invalid'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#sample').click(); assert page.locator('#diffs').inner_text()=='1'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML set_content, sample, filter, download, TTL scenario, invalidation, validation, 390px, no JS errors/HTTP requests')
