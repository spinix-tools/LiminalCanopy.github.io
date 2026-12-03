from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text()); assert '500 ms' in page.locator('#status').inner_text(); assert page.locator('#rows tr').count()==3
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    text=Path(d.value.path()).read_text(); assert '00:00:00,500 --> 00:00:02,500' in text and '新しい朝が来るよ' in text
    page.locator('#cap').fill('499'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '成立しません' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.locator('#locks').fill('1'); page.locator('#run').click(); assert '成立しません' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.locator('#file').set_input_files({'name':'sample.srt','mimeType':'text/plain','buffer':text.encode()}); page.wait_for_function("document.getElementById('src').value.includes('00:00:00,500')"); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '0 ms' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.locator('#src').fill('invalid'); page.locator('#run').click(); assert page.locator('#save').is_disabled(); assert '不正' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests); browser.close()
    print('Chromium set_content, sample, SRT export/import, cap, lock, invalid input, stale results, mobile width: PASS; JS exceptions and HTTP requests: 0')
