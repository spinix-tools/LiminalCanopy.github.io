from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#bridge').inner_text()=='52'
    assert page.locator('#beats').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']['throws']==[5,2]
    page.locator('#cap').select_option('4');assert page.locator('#output').is_hidden();page.locator('#run').click();assert page.locator('#bridge').inner_text()=='4414'
    page.locator('#cap').select_option('3');page.locator('#run').click();assert page.locator('#output').is_hidden() and page.locator('#trade').is_visible()
    page.locator('#from').fill('32');page.locator('#run').click();assert page.locator('#trade').is_hidden() and 'Invalid siteswap' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#bridge').inner_text()=='52'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, reset, invalidation, no-path, invalid input, download, 390px width: PASS; 0 JS errors / HTTP requests')
