from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==5
    assert page.locator('#stats strong').all_text_contents()==['5','4','1']
    assert '60 → 80' in page.locator('#rows tr').first.inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['rows'][0]['margin']['mm']==-6
    page.locator('#dim').fill('0');assert page.locator('#results').is_hidden()
    page.locator('#mass').fill('0');page.locator('#run').click();assert page.locator('#stats strong').all_text_contents()==['5','0','0']
    page.locator('#data').fill('1,2,3,0');page.locator('#run').click();assert page.locator('#results').is_hidden() and page.locator('#error').inner_text()
    page.locator('#reset').click();assert page.locator('#rows tr').count()==5
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium inline HTML, sample, JSON download, invalidation, zero uncertainty, invalid input, reset, mobile width; 0 JS errors, 0 HTTP requests')
