from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1050},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert '総移動量 7 mm' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#broken');assert '不成立' in page.locator('#result').inner_text()
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert not data['out']['ok']
    page.fill('#seams','A,12,B,8\nB,20,C,8\n# C,5,A,22');assert page.locator('#save').is_disabled()
    page.click('#run');assert '総移動量 7 mm' in page.locator('#result').inner_text()
    page.fill('#period','0');page.click('#run');assert page.locator('#save').is_disabled()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, conflict, JSON download, disable row, stale result, invalid input, 390px overflow, 0 JS errors / HTTP requests')
