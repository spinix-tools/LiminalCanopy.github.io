from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text()); page.wait_for_selector('#status')
    assert '停止' in page.locator('#status').inner_text(); assert page.locator('#blocked').inner_text()=='2'
    assert page.locator('#steps').inner_text()=='2'
    page.click('#trypark'); assert '成立' in page.locator('#status').inner_text(); assert page.locator('#steps').inner_text()=='5'
    with page.expect_download() as event: page.click('#save')
    download=event.value; report=json.loads(Path(download.path()).read_text()); assert report['result']['complete'] and len(report['result']['steps'])==5
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.fill('#park','X'); assert page.locator('#save').is_disabled(); page.click('#run'); assert '不明' in page.locator('#status').inner_text(); assert page.locator('#save').is_disabled()
    page.click('#sample'); assert page.locator('#blocked').inner_text()=='2'
    page.fill('#data','A,1,1,1,1,2,1\nB,1,2,1,1,2,1'); page.click('#run'); assert '重複' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844}); page.click('#trypark'); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML set_content, cycle, parking, JSON download, invalidation, invalid ID, endpoint conflict, reset, 390px; 0 JS errors / HTTP requests')
