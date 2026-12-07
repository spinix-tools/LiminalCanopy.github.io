from pathlib import Path
import json
from playwright.sync_api import sync_playwright
folder=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':950},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((folder/'index.html').read_text())
    assert '2/3' in page.locator('#results').inner_text()
    assert '99.90%' in page.locator('#plan').inner_text()
    page.screenshot(path=str(folder/'desktop.png'),full_page=True)
    page.locator('#sample2').click();assert '1/3' in page.locator('#results').inner_text()
    page.locator('#add').click();assert page.locator('#rows .row').count()==2
    page.locator('#rows .row').last.locator('.d').fill('');assert page.locator('#save').is_disabled();assert page.locator('#error').inner_text()
    page.locator('#rows .row').last.locator('button').click();assert page.locator('#save').is_enabled()
    with page.expect_download() as dl: page.locator('#save').click()
    result=json.loads(dl.value.path().read_text());assert [c['g'] for c in result['candidates'] if not c['reason']]==['Aa']
    page.locator('#sample').click();page.locator('#n').fill('1');assert '50.00%' in page.locator('#plan').inner_text()
    page.locator('#n').fill('10');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(folder/'mobile.png'),full_page=True)
    assert not errors,errors;assert not external,external
    browser.close()
    print('Chromium set_content, inputs, add/remove, invalidation, JSON download, mobile width, zero JS errors and HTTP requests: PASS')
