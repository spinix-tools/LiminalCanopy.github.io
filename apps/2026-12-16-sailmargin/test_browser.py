from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert '2 / 4' in page.locator('#status').inner_text()
    assert page.locator('#rows tr').count()==4
    page.select_option('#boat','D'); assert 'A・B・C' in page.locator('#detail').inner_text() or all(i in page.locator('#detail').inner_text() for i in ['A','B','C'])
    with page.expect_download() as d: page.click('#save')
    payload=json.loads(Path(d.value.path()).read_text()); assert len(payload['rows'])==4
    page.fill('#data','A,10,1,0'); assert page.locator('#save').is_disabled(); page.click('#run'); assert page.locator('#error').inner_text()
    page.fill('#data','A,10,1,0\nB,10,1,0'); page.click('#run'); assert '0 / 2' in page.locator('#status').inner_text(); assert '1–1' in page.locator('#rows').inner_text()
    page.click('#reset'); assert '2 / 4' in page.locator('#status').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, comparison, JSON download, invalid input, tie, reset, mobile width, zero JS errors / HTTP requests passed')
