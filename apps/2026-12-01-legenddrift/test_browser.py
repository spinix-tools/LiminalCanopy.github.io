from pathlib import Path
import json, tempfile
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==6
    assert '2 / 6' in page.locator('#stats').inner_text()
    page.select_option('#filter','diff');assert page.locator('#rows tr').count()==2
    with page.expect_download() as d:page.click('#save')
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'report.json';d.value.save_as(path);assert json.loads(path.read_text())['counts']['diff']==2
    page.fill('#data','bad');assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#error').inner_text()
    page.click('#sample');page.select_option('#method','manual');page.fill('#data','<img src=x onerror=alert(1)>\t30\t30');page.click('#run');assert page.locator('#rows img').count()==0;assert '1 / 1' in page.locator('#stats').inner_text()
    page.click('#sample');page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, filter, JSON download, invalidation, invalid data, manual cuts, HTML injection, 390px layout, no JS errors or HTTP requests')
