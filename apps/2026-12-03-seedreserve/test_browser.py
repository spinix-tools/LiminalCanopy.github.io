from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#lower').inner_text()=='23粒'
    assert '判断できません' in page.locator('#status').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#x').fill('10'); assert page.locator('#result').is_hidden()
    page.get_by_role('button',name='計算する').click(); assert '満たします' in page.locator('#status').inner_text()
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(info.value.path().read_text()); assert data['x']==10 and data['met']
    page.locator('#n').fill('5');page.get_by_role('button',name='計算する').click();assert page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#lower').inner_text()=='23粒'
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close();print('Browser: same HTML via set_content, sample, editing, export, invalid input, reset, mobile, no JS errors or HTTP requests PASS')
