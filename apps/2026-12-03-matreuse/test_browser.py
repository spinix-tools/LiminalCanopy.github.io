from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '3 / 4' in page.locator('#results').inner_text()
    assert '70 mm' in page.locator('#results').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['matched']==3
    page.locator('#min').fill('500');assert page.locator('#save').is_disabled()
    page.locator('#target').fill('500');page.locator('#run').click();assert '0 / 4' in page.locator('#results').inner_text()
    page.locator('#prints').fill('A,0,3');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#reset').click();assert '3 / 4' in page.locator('#results').inner_text()
    page.locator('#prints').fill('<img src=x>,200,280');page.locator('#run').click();assert page.locator('#results img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: same HTML via set_content, sample, JSON download, stale state, infeasible, invalid, reset, inert HTML, 390px, no JS errors or HTTP requests')
