from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='2 件'
    assert '追加観察' in page.locator('#probe').inner_text()
    page.locator('#forward').click();assert '2ラウンド' in page.locator('#next').inner_text()
    page.locator('#prev').click();assert '1ラウンド' in page.locator('#next').inner_text()
    page.locator('#top').select_option('D');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#count').inner_text()=='1 件'
    with page.expect_download() as d:page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['candidates'][0]['n']==1
    page.locator('#seen').fill('Z Z Z Z Z Z Z Z');page.locator('#run').click();assert page.locator('#count').inner_text()=='0 件'
    page.locator('#seen').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium interactions, actual JSON download, zero HTTP requests/errors, 390px layout')
