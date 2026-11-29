from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text()); assert page.locator('#save').is_enabled()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#tick').fill('480'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#json').is_enabled() and page.locator('#save').is_disabled()
    page.locator('#end').click(); assert page.locator('#save').is_enabled()
    with page.expect_download() as d: page.locator('#json').click()
    assert json.loads(Path(d.value.path()).read_text())['tick']==960
    with page.expect_download() as d: page.locator('#save').click()
    repaired=Path(d.value.path()).read_bytes()
    page.locator('#file').set_input_files({'name':'repaired.mid','mimeType':'audio/midi','buffer':repaired})
    page.wait_for_function("document.querySelector('#warnings').textContent.includes('残留状態なし')")
    assert page.locator('#save').is_disabled()
    page.locator('#file').set_input_files({'name':'bad.mid','mimeType':'audio/midi','buffer':b'bad'})
    page.wait_for_function("document.querySelector('#status').textContent.includes('サイズ非対応')")
    assert page.locator('#json').is_disabled()
    page.locator('#demo').click(); assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external, (errors,external)
    browser.close(); print('PASS Chromium inline HTML, boundary, JSON/MIDI downloads, reimport, malformed file, 390px, zero JS errors / HTTP requests')
