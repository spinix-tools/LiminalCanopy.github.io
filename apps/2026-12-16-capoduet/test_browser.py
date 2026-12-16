from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='56'
    assert page.locator('#worst').inner_text()=='0'
    assert 'A カポ 4' in page.locator('#summary').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#choice','1')
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['candidateCount']==56 and data['selected']==data['top'][1]
    page.fill('#song','Bbmaj7/D C');assert page.locator('#output').is_hidden();page.click('#run');assert page.locator('#output').is_visible()
    page.fill('#song','<img src=x onerror=alert(1)>');page.click('#run');assert page.locator('#output').is_hidden() and page.locator('#status').get_attribute('class')=='error'
    page.click('#sample');page.fill('#ca','2');page.fill('#cb','2');page.click('#run');assert page.locator('#output').is_hidden() and 'なし' in page.locator('#status').inner_text()
    page.uncheck('#different');page.click('#run');assert page.locator('#count').inner_text()=='1'
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: sample, candidate selection, JSON download, invalidation, slash chord, invalid input, no candidate, toggle, reset, 390px, zero JS errors/HTTP requests')
    browser.close()
