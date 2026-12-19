from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    html=Path(__file__).with_name('index.html')
    page.set_content(html.read_text(),wait_until='load')
    assert page.locator('#paid').inner_text()=='7,700'
    assert page.locator('#count').inner_text()=='2'
    assert page.locator('#best').inner_text()=='400'
    assert page.locator('#out tr').count()==2
    with page.expect_download() as d:page.locator('#save').click()
    assert len(Path(d.value.path()).read_text().splitlines())==3
    page.locator('#fee').fill('600');assert page.locator('#results').is_hidden()
    page.locator('#run').click();assert page.locator('#best').inner_text()=='300'
    page.locator('#fee').fill('-1');page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#reset').click();assert page.locator('#best').inner_text()=='400'
    page.locator('#add').click();assert page.locator('#items tr').count()==4
    page.locator('#items tr').last.locator('button').click();assert page.locator('#items tr').count()==3
    page.locator('#run').click();page.locator('#sort').select_option('net')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML insertion, sample, CSV download, invalidation, error, reset, add/delete, sort, 390px, zero JS errors/HTTP requests')
