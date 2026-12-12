from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#rows tr').count()==30
    assert '42 / 42' in page.locator('#metrics').inner_text()
    assert page.locator('#board .blocker').count()==3
    page.select_option('#side','R');assert page.locator('#board .blocker').count()==2
    page.locator('#rows button').first.click();assert page.locator('#pos').input_value()!='518'
    page.select_option('#limit','0');assert page.locator('#save').is_disabled()
    page.click('#run');assert '候補なし' in page.locator('#missing').inner_text()
    page.fill('#excluded','960');page.click('#run');assert page.locator('#error').inner_text();assert page.locator('#save').is_disabled()
    page.click('#reset');assert page.locator('#rows tr').count()==30
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text());assert len(data['selected'])==30 and data['covered']==42
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium UI, stale result invalidation, invalid input, reset, JSON download, 390px layout, 0 JS errors / HTTP requests')
