from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#message').inner_text().startswith('成立')
    assert page.locator('#rows tr').count()==3
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['result']['used']==70
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#short').click(); assert '不足' in page.locator('#message').inner_text(); assert page.locator('#save').is_disabled()
    page.locator('#reset').click(); page.locator('#orders').fill('180,125,10,30'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#rows tr').count()==1
    page.locator('#orders').fill('10,73,1,1');page.locator('#tol').fill('0');page.locator('#run').click();assert '成立しない' in page.locator('#message').inner_text()
    page.locator('#orders').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#result').is_hidden()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True);assert not errors and not requests,(errors,requests);b.close()
print('Chromium: sample, download, shortage, edit invalidation, impossible, invalid, reset, 390px, no JS errors or HTTP requests PASS')
