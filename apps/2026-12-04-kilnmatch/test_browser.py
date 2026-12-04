from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['3 / 3','2','3']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    result=json.loads(Path(d.value.path()).read_text());assert len(result['sure'])==2 and len(result['possible'])==3
    page.fill('#pots','<img src=x onerror=alert(1)>, 81, 81');assert page.locator('#results').is_hidden();assert page.locator('#save').is_disabled()
    page.click('#run');assert page.locator('#matrix img').count()==0;assert '<img' in page.locator('#matrix').inner_text()
    page.fill('#hi','0');page.click('#run');assert '上限' in page.locator('#error').inner_text();assert page.locator('#results').is_hidden()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, JSON, invalidation, text escaping, error, reset, 390px, no HTTP requests or JS errors')
