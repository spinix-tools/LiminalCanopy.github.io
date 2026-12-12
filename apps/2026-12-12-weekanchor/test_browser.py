from pathlib import Path
from playwright.sync_api import sync_playwright
import json

root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert page.locator('#rank tbody tr').count()==4
    assert '120分' in page.locator('#summary').inner_text()
    page.locator('#anchor').select_option('UTC')
    assert '23:00' in page.locator('#detail tbody tr').first.inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    result=json.loads(d.value.path().read_text()); assert result['plans'][0]['total']==120
    page.locator('#weeks').fill('0'); assert not page.locator('#results').is_visible()
    page.locator('#run').click(); assert page.locator('#status').get_attribute('class')=='error'
    page.locator('#first').fill('2027-03-07T07:30');page.locator('#weeks').fill('3');page.locator('#zones').fill('America/New_York,09:00,18:00');page.locator('#run').click();page.locator('#anchor').select_option('America/New_York');assert '未成立' in page.locator('#detail tbody tr').nth(1).inner_text()
    page.locator('#reset').click(); assert '120分' in page.locator('#summary').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser: sample, anchor switch, JSON, invalidation, bad input, gap, reset, 390px, no JS errors or HTTP requests passed')
