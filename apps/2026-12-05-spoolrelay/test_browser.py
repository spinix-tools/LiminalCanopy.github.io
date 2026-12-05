from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '2件 → 最適割当: 3件' in page.locator('#comparison').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#buffer').fill('10')
    assert page.locator('#output').is_hidden() and page.locator('#export').is_disabled()
    page.locator('#run').click()
    assert '2 / 3' in page.locator('#stats').inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['buffer']==10 and data['result']['count']==2
    page.locator('#jobs').fill('bad')
    page.locator('#run').click()
    assert '入力エラー' in page.locator('#status').inner_text() and page.locator('#output').is_hidden()
    page.locator('#reset').click()
    assert '3 / 3' in page.locator('#stats').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, buffer, invalidation, download, validation, reset, 390px, no JS errors/HTTP requests passed')
