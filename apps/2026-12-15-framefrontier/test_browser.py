from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '132–212' in page.locator('#result').inner_text()
    assert page.locator('#next tbody tr').count()==11
    assert page.locator('#next tbody tr').last.inner_text().split()[2]=='200'
    page.locator('#next tbody tr').last.get_by_role('button').click()
    assert '最終 200点' in page.locator('#witness').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['best']==200 and data['max']==212
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#keys button').nth(10).click();assert '10フレーム' in page.locator('#position').inner_text()
    page.locator('#undo').click();assert '9フレーム' in page.locator('#position').inner_text()
    page.locator('#target').fill('301');assert page.locator('#save').is_disabled() and page.locator('#next').inner_text()==''
    page.locator('#demo').click();page.locator('#reset').click();assert '0–300' in page.locator('#result').inner_text()
    for i in range(12):page.locator('#keys button').nth(10).click()
    assert page.locator('#position').inner_text()=='ゲーム終了' and '300–300' in page.locator('#result').inner_text()
    page.locator('#demo').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: input/undo/reset, witness, JSON, invalid target, perfect game, mobile width; 0 JS errors / HTTP requests')
