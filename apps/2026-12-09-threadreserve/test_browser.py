from playwright.sync_api import sync_playwright
from pathlib import Path
import json
here=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((here/'index.html').read_text())
    assert page.locator('.metric').all_text_contents()==['2 / 4 作品','3 / 4 作品']
    page.screenshot(path=str(here/'desktop.png'),full_page=True)
    with page.expect_download() as download: page.locator('#save').click()
    data=json.loads(Path(download.value.path()).read_text()); assert data['guaranteed']['best']==2 and data['optimistic']['intersection']==1
    page.locator('#stock').fill('x,5,2'); assert page.locator('#save').is_disabled();assert page.locator('#result').inner_text()==''
    page.locator('#run').click();assert '逆転' in page.locator('#status').inner_text()
    page.locator('#stock').fill('x,10,10');page.locator('#needs').fill('one,x,5\ntwo,x,5');page.locator('#run').click();assert page.locator('.metric').all_text_contents()==['2 / 2 作品','2 / 2 作品']
    page.locator('#reset').click();assert page.locator('.metric').all_text_contents()==['2 / 4 作品','3 / 4 作品']
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(here/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: initial, JSON download, stale invalidation, error, edit, reset, mobile overflow; 0 JS errors / HTTP requests')
