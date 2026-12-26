from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.metric b').all_text_contents()==['5','6','2']
    assert page.locator('#rows tr').count()==8
    assert page.locator('#rows tr').nth(6).inner_text().endswith('なし / None')
    assert page.locator('#rows tr').nth(0).inner_text().endswith('全案 / All')
    assert page.locator('#rows tr').nth(3).inner_text().endswith('一部 / Some')
    with page.expect_download() as d: page.click('#save')
    assert json.loads(d.value.path().read_text())['result']['max']==6
    page.fill('#jobs','P,1,Z'); assert page.locator('#results').is_hidden()
    page.click('#run'); assert 'Invalid approved slots' in page.locator('#msg').inner_text()
    page.click('#sample'); assert page.locator('.metric b').all_text_contents()==['5','6','2']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content sample, classification, export, validation, reset, 390px, no errors/HTTP: PASS')
