from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#summary').inner_text()=='1 / 8 サイズ成立'
    page.select_option('#inspect','3')
    assert page.locator('#detail tr').nth(1).inner_text().split()==['2','23','21','20','2']
    page.click('#fix');assert page.locator('#summary').inner_text()=='8 / 8 サイズ成立'
    with page.expect_download() as download:page.click('#save')
    data=json.loads(Path(download.value.path()).read_text());assert data['a']['valid']==list(range(1,9))
    page.fill('#rows','bad');assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#error').inner_text()
    page.click('#reset');assert page.locator('#summary').inner_text()=='1 / 8 サイズ成立'
    page.fill('#start','0,0');page.fill('#end','0,0');page.fill('#rows','0,0,0,0');page.click('#run');assert page.locator('#summary').inner_text()=='0 / 8 サイズ成立';assert '0目は対象外' in page.locator('#detail').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: initial, details, repair, JSON download, stale result, invalid input, reset, zero count, 390px, no exceptions or requests: PASS')
