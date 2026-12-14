from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '800.00' in page.locator('#metrics').inner_text()
    assert '68.56' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#group').fill('slow'); assert page.locator('#result').is_hidden(); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '0.95' in page.locator('#metrics').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    record=json.loads(Path(d.value.path()).read_text()); assert record['result']['group']=='slow'; assert abs(record['result']['k']-.95)<1e-9
    page.locator('#sy').fill('0'); page.locator('#run').click(); assert page.locator('#status').get_attribute('class')=='error'; assert page.locator('#result').is_hidden()
    page.locator('#reset').click(); assert '800.00' in page.locator('#metrics').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium sample, group change, invalidation, JSON download, invalid input, reset, 390px width passed; JS errors=0 HTTP requests=0')
    browser.close()
