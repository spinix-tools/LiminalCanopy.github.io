from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '12 → 7' in page.locator('#proposal').inner_text()
    page.select_option('#focus','1'); assert 'Cable' in page.locator('#detail').inner_text()
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text()); assert data['result']['base']['worst']==12 and data['result']['best']['worst']==7
    page.click('#apply'); assert '7' in page.locator('#metrics').inner_text()
    page.fill('#boxes','A:1,A:2'); assert page.locator('#report').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run'); assert page.locator('#error').inner_text()
    page.click('#reset'); assert '12 → 7' in page.locator('#proposal').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: audit, details, JSON, apply, invalidation, invalid input, reset, 390px, no JS errors or HTTP requests PASS')
