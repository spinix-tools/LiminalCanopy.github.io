from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '成立 / Feasible' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
    print(page.locator('#status').inner_text(),page.locator('#summary').inner_text())
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    out=Path(d.value.path()).read_text();assert '小さな違いを丁寧に確かめよう' in out
    page.locator('#cap').fill('0');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '成立なし' in page.locator('#status').inner_text()
    page.locator('#cap').fill('500');page.locator('#locks').fill('2');page.locator('#run').click();assert '成立なし' in page.locator('#status').inner_text()
    page.locator('#locks').fill('');page.locator('#src').fill('bad');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.locator('#run').click();assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, download, invalidation, cap, lock, invalid SRT, mobile 390px, no JS errors / HTTP requests passed')
    browser.close()
