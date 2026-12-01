from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#minimum').inner_text()=='2'
    assert page.locator('#peak').inner_text()=='4'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    assert json.loads(Path(d.value.path()).read_text())['minimum']==2
    page.locator('#channels').fill('1');assert page.locator('#export').is_disabled()
    page.locator('#run').click();assert '不足' in page.locator('#status').inner_text()
    page.locator('#notes').fill('<script>,0,1,60,0');page.locator('#run').click();assert '不正' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#export').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: sample, download, capacity failure, invalid input, reset, mobile width, no JS errors or HTTP requests: PASS')
