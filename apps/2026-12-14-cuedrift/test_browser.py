from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics tr').count()==3
    assert '0.0 ms' in page.locator('#metrics tr').nth(2).inner_text()
    page.select_option('#model','jump')
    assert page.locator('#preview tr').count()==6
    with page.expect_download() as d: page.click('#save')
    assert '00:00:37,000 --> 00:00:39,000' in Path(d.value.path()).read_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.fill('#cut','11'); assert page.locator('#save').is_disabled()
    page.click('#run'); assert page.locator('#metrics tr').count()==2
    page.fill('#anchors','bad'); page.click('#run'); assert page.locator('#status').get_attribute('class')=='error'
    page.click('#sample'); page.select_option('#model','jump')
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.locator('#file').set_input_files({'name':'test.srt','mimeType':'text/plain','buffer':b'1\n00:00:01,000 --> 00:00:02,000\n<b>test</b>\n'})
    page.wait_for_function("document.getElementById('srt').value.includes('<b>test</b>')")
    assert page.locator('#save').is_disabled()
    assert not errors and not requests, (errors,requests)
    browser.close()
    print('Chromium: sample, model selection, actual download, invalidation, invalid input, 390px, file load, no page errors/network: PASS')
