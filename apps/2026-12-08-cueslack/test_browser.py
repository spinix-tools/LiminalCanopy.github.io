from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#shift').inner_text()=='325 ms'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    s=Path(d.value.path()).read_text(); assert '風の音を聞いて' in s and '00:00:00,675' in s, s
    page.locator('#budget').fill('324'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '不成立' in page.locator('#status').inner_text()
    page.locator('#cuts').fill('2'); page.locator('#run').click(); assert 'カットを跨ぐ' in page.locator('#status').inner_text()
    page.locator('#reset').click(); assert page.locator('#shift').inner_text()=='325 ms'
    page.locator('#file').set_input_files({'name':'test.srt','mimeType':'text/plain','buffer':b'1\n00:00:00,000 --> 00:00:02,000\nhello'})
    page.wait_for_function("document.querySelector('#rows').textContent.includes('hello')")
    page.locator('#src').fill('1\n00:00:00,000 --> 00:00:02,000\n<img src=x onerror=alert(1)>')
    page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close();print('Browser: sample, download, invalidation, infeasible, cut, reset, local file, literal text, mobile overflow, zero JS exceptions / HTTP requests passed')
