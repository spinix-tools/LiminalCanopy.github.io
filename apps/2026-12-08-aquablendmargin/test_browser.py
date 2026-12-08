from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#total').inner_text()=='66'
    assert page.locator('#nominal').inner_text()=='5'
    assert page.locator('#robust').inner_text()=='1'
    assert '400 mL' in page.locator('#volumes').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#choice').select_option('1')
    assert page.locator('#volumes').inner_text()!='A: 400 mL　B: 300 mL　C: 300 mL'
    with page.expect_download() as dl:page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert sum(data['selected']['v'])==1000 and not data['selected']['safe']
    page.locator('#stress').click();assert page.locator('#robust').inner_text()=='0' and page.locator('#nominal').inner_text()=='5'
    page.locator('#t1').fill('3');assert page.locator('#results').is_hidden();page.locator('#run').click();assert '刻み' in page.locator('#error').inner_text()
    page.locator('#reset').click()
    for i in range(3):page.locator(f'#s{i}-4').fill('0')
    page.locator('#run').click();assert page.locator('#total').inner_text()=='0' and page.locator('#save').is_disabled()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: initial, selection, download, stress, invalidation, invalid step, no capacity, mobile overflow, no page errors/network: PASS')
