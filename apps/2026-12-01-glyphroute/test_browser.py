from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#message').inner_text()=='監査完了。'
    print('sample:',page.locator('#metrics').inner_text(),page.locator('#summary').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(d.value.path().read_text());assert data['totals']['lost']>0 and data['totals']['changed']>0
    page.locator('#filter').select_option('all');assert page.locator('#rows tr').count()==len(data['rows'])
    page.locator('#next').fill('invalid');assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#message').get_attribute('class')=='error'
    page.locator('#sample').click();page.locator('#pages').fill('P|<img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium UI, JSON download, invalidation, rejection, safe rendering, 390px, zero HTTP and JS errors: passed')
