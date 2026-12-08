from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); assert '350 g' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#budget').fill('200'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '2 / 3' in page.locator('#metrics').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    result=json.loads(Path(d.value.path()).read_text()); assert result['result']['covered']==2 and result['inputs']['budget']==200
    page.locator('#eyes').fill('invalid'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#result').is_hidden()
    page.locator('#reset').click(); assert '350 g' in page.locator('#metrics').inner_text()
    page.locator('#eyes').fill('<img src=x onerror=alert(1)>,25,60,150'); page.locator('#run').click(); assert page.locator('img').count()==0
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, controls, JSON, invalidation, text safety, 390px, zero HTTP and page errors: PASS')
