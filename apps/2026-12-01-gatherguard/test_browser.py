from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4 p' in page.locator('#result').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    with page.expect_download() as d: page.locator('#export').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['best']['blanks']==4 and report['baseline']['blanks']==16
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.locator('#protected').fill('19');assert page.locator('#export').is_disabled();page.locator('#run').click();assert '分離禁止' in page.locator('#error').inner_text();assert page.locator('#export').is_disabled()
    page.locator('#sample').click();page.locator('#direction').select_option('right');page.locator('#run').click()
    with page.expect_download() as d: page.locator('#export').click()
    right=json.loads(Path(d.value.path()).read_text());assert right['best']['gathers'][0]['imposition'][0]['front']==report['best']['gathers'][0]['imposition'][0]['front'][::-1]
    page.locator('#sizes').fill('<img src=x onerror=alert(1)>');page.locator('#run').click();assert '整数' in page.locator('#error').inner_text();assert page.locator('#export').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':1200,'height':900});page.screenshot(path=str(root/'desktop.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, JSON download, stale state, conflict, right binding, invalid input, 390px layout; 0 errors/HTTP requests')
