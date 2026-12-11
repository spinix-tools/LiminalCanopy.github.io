from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '容量 1 件' in page.locator('#status').inner_text()
    assert page.locator('#rows tr').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#fixed').click();assert '条件内で成立' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['feasible'] and data['stockUsed']==100 and data['waterUsed']==310
    page.locator('#stock').fill('90');assert page.locator('#result').is_hidden();page.locator('#run').click();assert '原液 10 µL' in page.locator('#status').inner_text()
    page.locator('#nodes').fill('A A 2 1 10');page.locator('#run').click();assert page.locator('#result').is_hidden() and '親' in page.locator('#status').inner_text()
    page.locator('#example').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium example/fix, JSON, invalidation, stock deficit, invalid parent, mobile width, zero JS errors/HTTP requests')
