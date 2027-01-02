from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#status').inner_text()=='全窓成立'
    assert page.locator('#mean').inner_text()=='4.08 → 2.58'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    with page.expect_download() as d: page.click('#csv')
    assert len(Path(d.value.path()).read_text().strip().splitlines())==201
    page.click('[data-mode="optimal"]');page.wait_for_function("document.querySelector('#audioStatus').textContent==='再生中'")
    page.click('#stop');assert page.locator('#stop').is_disabled()
    page.fill('#protect','0,10,1');assert page.locator('#result').is_hidden();page.click('#run');assert '未達' in page.locator('#status').inner_text()
    page.fill('#kicks','0,11,1');page.click('#run');assert page.locator('#error').inner_text();assert page.locator('#result').is_hidden()
    page.click('#reset');assert page.locator('#status').inner_text()=='全窓成立'
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium PASS: sample, CSV, playback/stop, conflicts, invalid input, invalidation, reset, mobile width, no HTTP/JS errors')
