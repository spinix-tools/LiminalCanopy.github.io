from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['1','2','3']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#rejects').fill('J1,L2')
    assert not page.locator('#output').is_visible() and page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('#stats strong').all_text_contents()==['1','1','2']
    with page.expect_download() as d: page.locator('#save').click()
    assert len(json.loads(Path(d.value.path()).read_text())['certain'])==1
    page.locator('#jars').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text() and not page.locator('#output').is_visible()
    page.locator('#demo').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: browser initial, exclusions, invalidation, JSON download, invalid input, reset, 390px overflow, no page errors or HTTP requests')
