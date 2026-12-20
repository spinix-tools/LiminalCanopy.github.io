from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#result').is_visible()
    assert '候補：B' in page.locator('#recommend').inner_text()
    assert '2,400' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#mode0').select_option('rolling')
    assert page.locator('#result').is_hidden()
    page.locator('#run').click()
    assert '候補：A' in page.locator('#recommend').inner_text()
    page.locator('#use2').check();page.locator('#run').click()
    assert page.locator('#summary tr').count()==3
    with page.expect_download() as d: page.locator('#save').click()
    assert len(json.loads(d.value.path().read_text())['rows'])==3
    page.locator('#unit0').fill('0');page.locator('#run').click()
    assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
    page.locator('#reset').click();assert '候補：B' in page.locator('#recommend').inner_text()
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium initial, mode change, 3 lots, JSON download, invalid input, reset, mobile width; 0 JS errors / HTTP requests')
