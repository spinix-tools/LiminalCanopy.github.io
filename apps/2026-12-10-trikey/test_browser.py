from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    try:
        page.goto((root/'index.html').as_uri())
        mode='file URL'
    except Exception:
        page.set_content((root/'index.html').read_text())
        mode='HTML set_content'
    assert page.locator('#rows tr').count()==3
    assert 'キー候補により' in page.locator('#verdict').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['critical']==15 and data['status']=='mixed'
    page.fill('#data','G1,7,3,2,L\nG2,3,6,9,R')
    assert page.locator('#save').is_disabled() and not page.locator('#output').is_visible()
    page.click('#run'); assert '全候補で棄却' in page.locator('#verdict').inner_text()
    page.select_option('#alpha','0.01'); page.click('#run'); assert '全候補で非棄却' in page.locator('#verdict').inner_text()
    page.fill('#data','bad');page.click('#run');assert page.locator('#message').get_attribute('class')=='error'
    page.click('#sample');assert page.locator('#rows tr').count()==3
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('PASS:',mode,'sample, download, invalidation, both verdicts, alpha, invalid input, reset, 390px, no JS errors/HTTP requests')
