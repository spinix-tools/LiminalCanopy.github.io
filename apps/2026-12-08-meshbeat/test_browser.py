from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert page.locator('#rows tr').count()==8
    assert '一致' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#rows button').first.click()
    assert float(page.locator('#angle').input_value())>0
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['samples'])==180 and data['p']['angle']==float(page.locator('#angle').input_value())
    page.locator('#mx').fill('0'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '範囲' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#rows tr').count()==8
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: direct HTML loading, initial result, candidate apply, JSON export, invalid input, reset, 390px layout; 0 JS errors, 0 external HTTP requests')
