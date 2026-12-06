from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#verdict').inner_text()=='両立しない'
    print('Sample:',page.locator('#extra').inner_text(),page.locator('#summary').inner_text(),page.locator('#spread').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#uniform');assert page.locator('#verdict').inner_text()=='両立可能'
    with page.expect_download() as dl: page.click('#save')
    d=json.loads(Path(dl.value.path()).read_text()); assert len(d['rows'])==8 and d['extra']==0
    page.fill('#data','100,,100');assert page.locator('#result').is_hidden()
    page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#message').inner_text()
    page.click('#sample');assert page.locator('#result').is_visible()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML, both samples, real JSON download, invalidation and rejection, recovery, mobile width, zero HTTP requests and JS errors.')
