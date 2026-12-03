from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '450 ms' in page.locator('#status').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as info: page.locator('#save').click()
    data=Path(info.value.path()).read_text()
    assert '00:00:00,550 --> 00:00:02,050' in data and '00:00:05,000 --> 00:00:06,000' in data
    page.locator('#limit').fill('449');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '許容幅を超過' in page.locator('#status').inner_text()
    page.locator('#locks').fill('1');page.locator('#run').click();assert '成立不能' in page.locator('#status').inner_text()
    page.locator('#src').fill('invalid');page.locator('#run').click();assert '不正' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#save').is_enabled()
    page.locator('#file').set_input_files({'name':'test.srt','mimeType':'text/plain','buffer':data.encode()})
    page.wait_for_function("document.getElementById('src').value.includes('00:00:00,550')")
    page.locator('#run').click();assert '0 ms' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, SRT download/import, limit, fixed impossibility, invalidation, invalid input, reset, 390px, zero JS errors/HTTP requests passed')
    browser.close()
