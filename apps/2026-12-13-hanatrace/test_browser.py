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
    assert page.locator('#stats strong').all_text_contents()==['8枚','32枚','24枚']
    print(page.locator('#moves').inner_text())
    page.locator('#choice').select_option('4');assert '合計 4枚' in page.locator('#distribution').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']==4 and data['moves'][3]['immediate']==4
    page.locator('#v0_0').fill('4');assert not page.locator('#output').is_visible()
    page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#demo').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: initial, move selection, JSON download, invalidation, invalid input, reset, 390px overflow, no JS errors or HTTP requests')
