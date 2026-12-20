from pathlib import Path
from playwright.sync_api import sync_playwright
import json, shutil
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '1 / 3' in page.locator('#summary').inner_text()
    assert page.locator('.result').count()==3
    assert page.locator('.warn').count()==2
    page.locator('#target').fill('30');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '3 / 3' in page.locator('#summary').inner_text()
    with page.expect_download() as download: page.locator('#save').click()
    data=json.loads(Path(download.value.path()).read_text());assert data['target']==30 and len(data['groups'])==3
    page.locator('#data').fill('A,15,0,0');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#clear').click();assert page.locator('#data').input_value()==''
    page.locator('#sample').click();assert '1 / 3' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('Chromium HTML injection: sample, target update, stale result, JSON, invalid input, clear/reset, 390px, 0 JS errors, 0 HTTP requests: PASS')
    browser.close()
