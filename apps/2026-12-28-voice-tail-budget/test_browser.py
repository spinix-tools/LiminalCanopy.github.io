from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['6','0','4','100 ms']
    with page.expect_download() as d: page.locator('#save').click()
    a=json.loads(Path(d.value.path()).read_text()); assert a['safe']==100 and len(a['notes'])==9
    page.locator('#limited').click();page.wait_for_function("document.querySelector('#status').textContent==='制限ありを再生中'");page.locator('#stop').click();assert page.locator('#status').inner_text()=='停止'
    page.locator('#full').click();page.wait_for_function("document.querySelector('#status').textContent==='制限なしを再生中'");page.locator('#stop').click()
    page.locator('#safe').click();assert page.locator('#stats b').all_text_contents()==['3','0','0','100 ms']
    page.locator('#notes').fill('0,10,60\n0,10,62'); assert not page.locator('#results').is_visible();page.locator('#voices').fill('1');page.locator('#run').click();assert page.locator('#safe').is_disabled();assert '成立不能' in page.locator('#stats').inner_text()
    page.locator('#notes').fill('invalid');page.locator('#run').click();assert not page.locator('#results').is_visible();assert '3項目' in page.locator('#status').inner_text()
    page.locator('#demo').click(); assert page.locator('#results').is_visible();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors; assert not requests,requests
    browser.close();print('Chromium UI, JSON, audio start/stop, invalidation, impossible and invalid input, mobile layout: PASS; no page errors or network requests')
