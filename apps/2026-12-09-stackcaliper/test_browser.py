from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':800},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#sure').inner_text()=='112枚'
    assert page.locator('#maybe').inner_text()=='117枚'
    assert '判定保留' in page.locator('#status').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#target').fill('112');assert '収納可能' in page.locator('#status').inner_text()
    page.locator('#target').fill('118');assert '収納不可' in page.locator('#status').inner_text()
    page.locator('#samples').fill('10,5,0\n20,2,0');assert '矛盾' in page.locator('#error').inner_text();assert page.locator('#save').is_disabled();assert page.locator('#result').is_hidden()
    page.locator('#reset').click();assert page.locator('#target').input_value()=='115'
    with page.expect_download() as d:page.locator('#save').click()
    payload=json.loads(d.value.path().read_text());assert payload['sure']==112 and payload['maybe']==117 and payload['n']==115
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: direct HTML, 3 statuses, invalidation, reset, JSON download, mobile width, 0 JS errors, 0 HTTP requests')
