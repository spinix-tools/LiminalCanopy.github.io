from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#metrics b').all_text_contents()==['2','1','0']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as info:page.locator('#save').click()
    data=json.loads(info.value.path().read_text());assert len(data['results'])==4
    page.locator('#after').fill('shop.example.test | error')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#metrics b').all_text_contents()==['0','0','4']
    page.locator('#after').fill('invalid');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert page.locator('#metrics b').all_text_contents()==['2','1','0']
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS browser: sample, JSON download, invalidation, error, reset, 390px, no JS errors or HTTP requests')
