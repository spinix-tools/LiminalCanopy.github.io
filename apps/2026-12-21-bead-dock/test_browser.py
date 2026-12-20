from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.tile').count()==2
    print('sample:',page.locator('#status').inner_text(), page.locator('.stat').all_inner_texts())
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['example'])==2 and len(set(c['slot'] for c in data['example']))==2
    page.locator('#size').fill('2'); assert page.locator('#save').is_disabled()
    page.locator('#target').fill('AAAA\nAAAA');page.locator('#observed').fill('??\n??\n\n??\n??');page.locator('#run').click()
    assert page.locator('select').first.locator('option').count()==16
    page.locator('select').first.select_option(index=9)
    assert page.locator('.tile').first.locator('.unknown').count()==4
    page.locator('#mirror').uncheck();page.locator('#run').click();assert page.locator('select').first.locator('option').count()==8
    page.locator('#observed').fill('bad');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert page.locator('.tile').count()==2
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('PASS: sample, JSON download, candidate change, mirror off, invalidation, invalid input, reset, mobile width, zero JS errors and HTTP requests')
    browser.close()
