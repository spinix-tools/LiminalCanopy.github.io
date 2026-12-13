from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#gain').inner_text()=='2'
    assert page.locator('#score').inner_text()=='9'
    assert page.locator('#used').inner_text()=='3 / 3'
    assert page.locator('#matrix .planned').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(d.value.path().read_text());assert len(data['tiles'])==3 and data['result']['score']==9
    page.locator('#budget').fill('0');assert page.locator('#gain').inner_text()=='0'
    page.locator('#budget').fill('91');assert page.locator('#save').is_disabled() and page.locator('#gain').inner_text()=='—'
    page.locator('#budget').fill('3');page.locator('#w1').fill('');assert page.locator('#save').is_disabled()
    page.locator('#w1').fill('5');assert page.locator('#save').is_enabled()
    page.locator('#ab1').check();assert page.locator('#gain').inner_text()=='3'
    page.locator('#names').fill('A\nA');page.locator('#apply').click();assert page.locator('#pairs tr').count()==6
    page.locator('#names').fill('<img src=x onerror=alert(1)>\nB');page.locator('#apply').click();assert page.locator('#pairs tr').count()==1 and page.locator('img').count()==0
    page.locator('#names').fill('\n'.join('G'+str(i) for i in range(10)));page.locator('#apply').click();page.locator('#budget').fill('90');assert page.locator('#gain').inner_text()=='45' and page.locator('#matrix .planned').count()==90
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.locator('#sample').click();page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium: sample, export, edit, invalid values, names, 10-glaze capacity, mobile width, no JS errors or HTTP requests: PASS')
