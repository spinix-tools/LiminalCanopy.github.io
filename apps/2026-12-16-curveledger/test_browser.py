from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '1 / 3' in page.locator('#summary').inner_text()
    assert page.locator('#matrix tbody tr').count()==9
    assert page.locator('#candidates tbody tr').count()==24
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert [x['smallest'] for x in report['results']]==[315,381,249]
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#margin').fill('bad');assert page.locator('#save').is_disabled() and page.locator('#output').is_hidden();page.locator('#run').click();assert 'Invalid number' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert '1 / 3' in page.locator('#summary').inner_text()
    page.locator('#cars').fill('<img src=x onerror=alert(1)>,40,40,60,20,0');page.locator('#run').click();assert page.locator('#matrix img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close();print('Chromium direct HTML, sample, 9/24 rows, JSON download, stale result, invalid input, literal HTML, 390px viewport: PASS; 0 page errors / HTTP requests')
