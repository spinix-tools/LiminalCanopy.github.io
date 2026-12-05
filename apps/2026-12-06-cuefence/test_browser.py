from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '900 ms' in page.locator('#metrics').inner_text()
    assert page.locator('#rows tr').count()==3
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=Path(d.value.path()).read_text();assert '00:00:05,000 --> 00:00:06,000\nまたね' in data
    assert '00:00:01,850 --> 00:00:03,600' in data
    page.locator('#shift').fill('0');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '不成立' in page.locator('#status').inner_text()
    page.locator('#source').fill('invalid');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert page.locator('#save').is_enabled()
    page.locator('#file').set_input_files({'name':'sample.srt','mimeType':'text/plain','buffer':data.encode()})
    page.wait_for_function("document.querySelector('#source').value.includes('00:00:01,850')")
    page.locator('#run').click();assert '0 ms' in page.locator('#metrics').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium direct HTML, download, file import, failure, reset, stale result, 390px, zero JS errors and HTTP requests: PASS')
