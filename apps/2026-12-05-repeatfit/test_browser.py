from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert '4/4' in page.locator('#metrics').inner_text() and '3/4' in page.locator('#metrics').inner_text()
    assert page.locator('#rows tr').count()==4
    with page.expect_download() as d: page.locator('#save').click()
    assert d.value.suggested_filename=='repeatfit-cuts.csv'
    assert len(Path(d.value.path()).read_text().splitlines())==5
    page.locator('#pieces').fill('10,640');assert page.locator('#results').is_hidden()
    page.locator('#run').click();assert '入力エラー' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#results').is_visible()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium calculation, CSV download, validation, invalidation, reset, 390px layout; 0 page errors / HTTP requests')
