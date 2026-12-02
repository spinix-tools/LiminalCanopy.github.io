from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1050},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '最少 2 人' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#impossible').click(); assert '成立不能' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.locator('#reserve').fill('15'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '時間窓不足' in page.locator('#status').inner_text()
    page.locator('#jobs').fill('wrong'); page.locator('#run').click(); assert page.locator('#save').is_disabled()
    page.locator('#sample').click()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['result']['crew']==2
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium UI, invalidation, invalid input, JSON download, 390px layout passed; 0 JS errors / HTTP requests')
