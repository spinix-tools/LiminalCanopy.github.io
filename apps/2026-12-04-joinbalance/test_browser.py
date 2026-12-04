from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert '200 → 200' in page.locator('#metrics').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    page.select_option('#mode','full');assert page.locator('#output').is_hidden();assert page.locator('#save').is_disabled()
    page.click('#run');assert '200 → 300' in page.locator('#metrics').inner_text()
    with page.expect_download() as d:page.click('#save')
    obj=json.loads(Path(d.value.path()).read_text());assert obj['total']['rows']==4 and obj['total']['aAbs']==100
    page.fill('#left','<img src=x onerror=alert(1)>\t10');page.click('#run');assert page.locator('#detail img').count()==0
    page.fill('#left','bad');page.click('#run');assert page.locator('#output').is_hidden();assert page.locator('#save').is_disabled()
    page.click('#sample');page.set_viewport_size({'width':1100,'height':850});page.screenshot(path=str(base/'desktop.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, full join, stale result, JSON download, HTML literal, invalid input, 390px, zero errors/HTTP passed')
