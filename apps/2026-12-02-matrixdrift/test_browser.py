from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric b').all_text_contents()==['4','4','1','1','2','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    report=json.loads(Path(dl.value.path()).read_text());assert report['diff']['counts']=={'lost':1,'added':1,'changed':2,'same':1}
    page.locator('#filter').select_option('lost');assert page.locator('.group').count()==1
    page.locator('#swap').click();assert 'macos-latest' in page.locator('.group').inner_text()
    page.locator('#before').fill('{');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert page.locator('#save').is_enabled()
    page.locator('#after').fill(json.dumps({'include':[{'os':'<img src=x onerror=alert(1)>','node':22}]}));page.locator('#run').click();assert page.locator('#groups img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, download, filter, swap, invalid input, safe rendering, mobile; 0 JS errors, 0 HTTP requests')
