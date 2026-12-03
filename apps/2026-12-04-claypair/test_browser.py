from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(),wait_until='load')
    assert page.locator('#metrics').inner_text().find('95 mm')>=0
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.fill('#high','4');assert page.locator('#result').is_hidden()
    page.click('#run');assert '候補なし' in page.locator('#status').inner_text()
    page.click('#reset');assert '候補があります' in page.locator('#status').inner_text()
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['wet']==95 and data['count']==2
    page.fill('#body','100,101');page.click('#run');assert page.locator('#result').is_hidden() and '必要です' in page.locator('#message').inner_text()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close();print('PASS: Chromium set_content, sample, invalid input, infeasible, reset, JSON download, mobile width, zero JS errors/network requests')
