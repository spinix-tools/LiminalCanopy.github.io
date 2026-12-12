from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#rows tr').count()==6
    assert page.locator('#metrics strong').all_text_contents()==['6','2','5','1']
    page.select_option('#filter','risk'); assert page.locator('#rows tr').count()==5
    with page.expect_download() as event: page.click('#download')
    result=json.loads(Path(event.value.path()).read_text()); assert len(result['rows'])==6 and result['groups'][0]['status']=='new'
    page.fill('#after','bad'); assert page.is_hidden('#result') and page.is_disabled('#download')
    page.click('#run'); assert '2列' in page.locator('#message').inner_text()
    page.click('#sample'); assert page.is_visible('#result')
    page.fill('#after','<img src=x onerror=alert(1)>\t036000291452');page.click('#run');assert page.locator('#rows img').count()==0
    page.click('#sample');page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: sample, filter, JSON, invalidation, invalid input, text escaping, 390px, 0 JS exceptions / HTTP requests')
