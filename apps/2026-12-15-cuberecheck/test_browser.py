from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text()); assert page.locator('.tile').count()==54
    assert '12候補' in page.locator('#status').inner_text();page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['distance']==2 and len(data['candidates'])==12
    page.locator('#lock').click();page.locator('#tile7').click();assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '11候補' in page.locator('#status').inner_text()
    page.locator('#unlock').click();page.locator('#run').click();page.locator('#candidate').select_option('1');assert page.locator('.selected').count()==2
    page.locator('#apply').click();page.locator('#run').click();assert '到達可能' in page.locator('#status').inner_text()
    page.locator('#solved').click();page.locator('#palette button').filter(has_text='R').click();page.locator('#tile0').click();page.locator('#run').click();assert '1箇所' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#run').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests);browser.close();print('Chromium PASS: 54 tiles, 12 candidates, lock, unlock, selection, apply, paint, JSON, 390px; no JS exceptions or HTTP requests')
