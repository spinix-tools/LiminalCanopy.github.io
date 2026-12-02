from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='4'
    print('sample:',page.locator('#next').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#answer button').filter(has_text='C →').click()
    n=int(page.locator('#count').inner_text()); assert n<4
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text());assert len(data['candidates'])==n and data['known']==3
    page.locator('#obs').fill('???');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert '確認済み' in page.locator('#error').inner_text()
    page.locator('#reset').click();page.locator('#tol').fill('1');page.locator('#run').click();assert int(page.locator('#count').inner_text())>=4
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close();print('Chromium HTML, answer, JSON, invalidation, validation, mobile width PASS; page errors=0, HTTP=0')
