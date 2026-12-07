from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert [page.locator('#'+x).inner_text() for x in ('finite','cyclic','new')]==['2','4','4']
    assert page.locator('#rows tr').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#base button').first.click(); assert page.locator('#draft').input_value().startswith('010011')
    page.locator('#plain').click();assert page.locator('#cyclic').inner_text()=='1'
    page.locator('#constant').click();assert page.locator('#cyclic').inner_text()=='∞'
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['cyclic']=='unbounded' and data['infinite']==8
    page.locator('#draft').fill('bad');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '長方形' in page.locator('#error').inner_text()
    page.locator('#sample').click();page.locator('#limit').fill('4');page.locator('#run').click();assert page.locator('#new').inner_text()=='0'
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.locator('#draft').fill('\n'.join('01'*16 if i%2==0 else '10'*16 for i in range(32)));page.locator('#run').click();assert page.locator('#tile .cell').count()==4096;assert page.locator('#cyclic').inner_text()=='1';assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, edit, presets, export, invalidation, threshold, mobile, 32x32, no page errors or HTTP requests: PASS')
