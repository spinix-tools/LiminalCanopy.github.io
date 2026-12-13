from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['28点','36点']
    assert page.locator('#rows tr').count()==6
    with page.expect_download() as info: page.click('#save')
    data=json.loads(info.value.path().read_text());assert data['both']['score']==36 and data['unit']=='0.1s'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.fill('#blocked','0,30');assert page.locator('#result').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run');assert page.locator('#stats strong').all_text_contents()==['0点','0点']
    page.fill('#duration','0');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#reset');assert page.locator('#stats strong').all_text_contents()==['28点','36点']
    page.fill('#cues','<img src=x onerror=alert(1)>,3,8,1,0,1');page.click('#run');assert page.locator('#rows td').first.inner_text().startswith('<img') and page.locator('#rows img').count()==0
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS browser sample, JSON download, all blocked, invalidation, invalid input, reset, literal HTML, mobile; zero JS errors / HTTP requests')
