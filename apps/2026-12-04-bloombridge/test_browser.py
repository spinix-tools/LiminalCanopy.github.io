from pathlib import Path
from playwright.sync_api import sync_playwright
import json, shutil
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert '5 → 0' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#budget').fill('0');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '5 → 5' in page.locator('#result').inner_text()
    page.locator('#reset').click()
    with page.expect_download() as dl:page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['best']['worst']==0 and data['best']['total']==0
    page.locator('#targets').fill('A,9,1');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#targets').fill('<img src=x onerror=alert(1)>,1,2');page.locator('#donors').fill('');page.locator('#run').click();assert page.locator('#result img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium set_content, sample, change invalidation, budget zero, reset, JSON download, invalid input, literal HTML, mobile width, zero page errors/HTTP requests.')
