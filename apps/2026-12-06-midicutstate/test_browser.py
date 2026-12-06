from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#heldIn').inner_text()=='2'
    assert page.locator('#heldOut').inner_text()=='1'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    assert 'CC64' in Path(dl.value.path()).read_text(encoding='utf-8-sig')
    page.locator('#start').fill('600'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '指定' in page.locator('#warnings').inner_text()
    data=page.evaluate('Array.from(demoMIDI())')
    page.locator('#file').set_input_files({'name':'test.mid','mimeType':'audio/midi','buffer':bytes(data)})
    page.wait_for_function("document.querySelector('#status').textContent.startsWith('test.mid')")
    assert page.locator('#heldIn').inner_text()=='0'
    page.locator('#file').set_input_files({'name':'bad.mid','mimeType':'audio/midi','buffer':b'bad'})
    page.wait_for_function("document.querySelector('#status').textContent.includes('終了')")
    assert page.locator('#save').is_disabled()
    page.locator('#demo').click(); assert page.locator('#heldIn').inner_text()=='2'
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    assert not requests,requests
    print('PASS: Chromium sample, input invalidation, CSV download, MIDI upload, malformed file, reset, 390px, 0 JS errors / HTTP requests')
    browser.close()
