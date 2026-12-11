from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#ok').inner_text()=='1' and page.locator('#bad').inner_text()=='5'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#repair').click(); assert page.locator('#ok').inner_text()=='3' and page.locator('#bad').inner_text()=='3'
    with page.expect_download() as d: page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text()); assert len(data['rows'])==6
    page.locator('#generate').click(); assert page.locator('#ok').inner_text()=='5' and page.locator('#bad').inner_text()=='0'
    page.locator('#version').fill('invalid'); assert page.locator('#download').is_disabled();page.locator('#run').click();assert '形式' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('PASS: HTML set_content, sample, repair, generate, JSON download, invalidation, invalid input, 390px layout; JS errors=0, HTTP requests=0')
    browser.close()
