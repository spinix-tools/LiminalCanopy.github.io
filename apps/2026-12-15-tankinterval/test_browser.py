from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '48.00 L' in page.locator('#status').inner_text()
    assert '36.00 L・条件外' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['optimal']['cost']==16 and not data['comparison']['ok']
    page.locator('#max').fill('0');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '成立する日程なし' in page.locator('#status').inner_text()
    page.locator('#reset').click();page.locator('#days input').nth(3).check();page.locator('#run').click();assert not page.locator('#save').is_disabled()
    page.locator('#manual').fill('0');page.locator('#run').click();assert '整数' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser: sample, download, infeasible, edit invalidation, checkbox, bad input, reset, mobile width passed; 0 JS errors, 0 HTTP requests')
