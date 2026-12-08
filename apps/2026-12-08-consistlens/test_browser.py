from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text());assert page.locator('#summary').inner_text().startswith('2編成・CV19変更 3両')
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['changes']==3
    page.locator('#clean').click();assert 'CV19変更 0両' in page.locator('#summary').inner_text();assert 'No findings' in page.locator('#issues').inner_text()
    page.locator('#roster').fill('A,S3,0,-,F\nB,S3,0,-,F');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#clean').is_disabled();assert 'Duplicate base' in page.locator('#issues').inner_text()
    page.locator('#roster').fill('bad');page.locator('#run').click();assert page.locator('#out').is_hidden();assert '5項目' in page.locator('#status').inner_text()
    page.locator('#roster').fill('<img src=x onerror=alert(1)>,L20,0,-,F');page.locator('#run').click();assert page.locator('#rows img').count()==0;assert '<img' in page.locator('#rows').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: Chromium set_content, sample, download, apply/re-audit, invalidation, duplicate, invalid input, literal HTML, mobile overflow, no JS errors/HTTP requests')
