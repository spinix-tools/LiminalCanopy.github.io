from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '800 ms' in page.locator('#status').inner_text()
    assert '300 ms' in page.locator('#detail').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    s=Path(d.value.path()).read_text();assert '00:00:01,100 --> 00:00:03,100' in s and '静かな街を歩こう' in s
    page.locator('#budget').fill('800');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '許容幅内' in page.locator('#detail').inner_text()
    page.locator('#locks').fill('1,2');page.locator('#run').click();assert '成立する配置なし' in page.locator('#status').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.locator('#file').set_input_files({'name':'sample.srt','mimeType':'text/plain','buffer':s.encode()});page.wait_for_function("document.querySelector('#status').textContent.includes('0 ms')")
    page.locator('#src').fill('invalid');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: initial, export, edits, locks, file import, malformed input, reset, mobile width passed; 0 page errors, 0 HTTP requests')
