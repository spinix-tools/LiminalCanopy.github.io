from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); page.wait_for_selector('#result')
    assert 'なし' in page.locator('#common').inner_text()
    assert '4 〜 6' in page.locator('#rows').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#sharedExample'); assert '5 〜 6' in page.locator('#common').inner_text()
    with page.expect_download() as download: page.click('#save')
    data=json.loads(Path(download.value.path()).read_text()); assert data['result']['ok'] and data['result']['min']==5 and data['result']['max']==6
    page.fill('#error','2'); assert not page.locator('#result').is_visible(); page.click('#run'); assert 'なし' in page.locator('#common').inner_text()
    page.fill('#gates','40 41'); page.click('#run'); assert not page.locator('#result').is_visible(); assert page.locator('#status').get_attribute('class')=='bad'
    page.click('#example'); assert page.locator('#result').is_visible()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium inline HTML, samples, download, edit invalidation, invalid input, reset, 390px, zero JS errors/HTTP requests')
