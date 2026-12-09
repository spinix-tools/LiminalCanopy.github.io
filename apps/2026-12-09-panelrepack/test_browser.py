from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1150,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '5/5' in page.locator('#out').inner_text()
    assert '800' in page.locator('#out').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as event: page.locator('#save').click()
    data=json.loads(Path(event.value.path()).read_text())
    assert data['result']['packed']==5 and data['result']['cost']==800
    page.locator('#boxes').fill('S1,440,340,40,200')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert '2/5' in page.locator('#out').inner_text()
    assert '単独でも適合箱なし' in page.locator('#out').inner_text()
    assert '割当競合' in page.locator('#out').inner_text()
    page.locator('#pad').fill('')
    page.locator('#run').click()
    assert '数値の範囲' in page.locator('#out').inner_text()
    assert page.locator('#save').is_disabled()
    page.locator('#reset').click()
    assert '5/5' in page.locator('#out').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    browser.close()
print('PASS: Chromium sample, JSON download, changed inventory, invalidation, invalid input, reset, 390px, zero HTTP requests / JS errors')
