from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text(),wait_until='load')
    assert '8 通り' in page.locator('#status').inner_text()
    assert '42,800円' in page.locator('#metrics').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    with page.expect_download() as info: page.click('#save')
    report=json.loads(Path(info.value.path()).read_text());assert report['maxTotal']==43600
    page.fill('#budget','100000');assert page.locator('#save').is_disabled();page.click('#run');assert '0 / 8' in page.locator('#metrics').inner_text()
    page.fill('#items','bad');page.click('#run');assert '入力エラー' in page.locator('#status').inner_text();assert page.locator('#results').is_hidden()
    page.click('#reset');assert '8 通り' in page.locator('#status').inner_text()
    assert not errors and not requests,(errors,requests)
    browser.close();print('PASS: HTML injection, Chromium mobile 390px, JSON download, edit/recompute, validation/reset, 0 JS errors / HTTP requests')
