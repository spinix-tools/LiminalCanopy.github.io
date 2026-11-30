from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#save').is_enabled(),page.locator('#status').inner_text()
    print(page.locator('#status').inner_text(),page.locator('#stats').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#report').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['ok'] and data['delta']>0
    with page.expect_download() as d: page.locator('#save').click()
    assert 'それでは出発' in Path(d.value.path()).read_text()
    page.locator('#cap').fill('0'); assert page.locator('#save').is_disabled();page.locator('#run').click();assert '修復不能' in page.locator('#status').inner_text()
    page.locator('#source').fill('bad');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: browser, two downloads, stale state, impossible/invalid, 390px, no JS errors or HTTP requests')
    b.close()
