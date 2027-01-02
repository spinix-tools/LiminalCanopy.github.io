from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert 'MIDI 64' in page.locator('#summary').inner_text()
    assert page.locator('#rows tr').count()==7
    for id in ['csv','mid','fixed']:
        with page.expect_download() as info: page.locator('#'+id).click()
        path=info.value.path(); assert path.stat().st_size>20
        if id!='csv': assert path.read_bytes()[:4]==b'MThd'
        else: assert len(path.read_text().splitlines())==8
    page.locator('#dst').fill('1'); assert page.locator('#mid').is_disabled()
    page.locator('#run').click(); assert 'レンジ超過あり' in page.locator('#status').inner_text()
    page.locator('#data').fill('bad'); page.locator('#run').click(); assert page.locator('#mid').is_disabled()
    page.locator('#reset').click(); assert 'MIDI 64' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, 3 downloads, invalidation, clipping, error, reset, mobile width, no errors or HTTP: PASS')
