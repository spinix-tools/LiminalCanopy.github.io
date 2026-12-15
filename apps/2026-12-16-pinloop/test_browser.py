from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert '231.42' in page.locator('#status').inner_text()
    assert '2 / 6' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    assert abs(json.loads(Path(d.value.path()).read_text())['length']-231.4159265359)<1e-8
    page.locator('#points').fill('0,0\n3,4'); assert page.locator('#save').is_disabled()
    page.locator('#calc').click(); assert '41.42' in page.locator('#status').inner_text()
    page.locator('#radius').fill(''); page.locator('#calc').click(); assert page.locator('#error').inner_text(); assert page.locator('#save').is_disabled()
    page.locator('#demo').click(); assert '231.42' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    print('Chromium: HTML direct load, sample, JSON download, edit invalidation, two posts, invalid input, reset, 390px, no JS errors or HTTP requests: PASS')
    browser.close()
