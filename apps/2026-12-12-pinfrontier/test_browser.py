from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    # Local file navigation may be restricted by the browser environment.
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert '184' in page.locator('#result').inner_text()
    assert '3回' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['best']['strikes']==3 and data['maximum']==184
    page.get_by_role('button',name='9本',exact=True).click()
    assert '目標到達不可' in page.locator('#result').inner_text()
    assert page.get_by_role('button',name='2本',exact=True).is_disabled()
    page.locator('#undo').click()
    assert '3回' in page.locator('#result').inner_text()
    page.locator('#target').fill('301'); assert page.locator('#export').is_disabled()
    page.locator('#target').fill(''); assert page.locator('#export').is_disabled()
    page.locator('#sample').click(); assert not page.locator('#export').is_disabled()
    page.locator('#reset').click(); page.locator('#target').fill('300')
    assert '12回' in page.locator('#result').inner_text()
    for _ in range(12): page.get_by_role('button',name='10本',exact=True).click()
    assert 'ゲーム終了' in page.locator('#turn').inner_text()
    assert '0回' in page.locator('#result').inner_text()
    assert page.get_by_role('button',name='0本',exact=True).is_disabled()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, download, next roll, undo, invalid target, reset, perfect game, mobile, no JS errors or HTTP requests: PASS')
