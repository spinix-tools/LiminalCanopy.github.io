from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '9 / 9 音' in page.locator('#stats').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#shift').fill('0')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert '途切れ' in page.locator('#summary').inner_text()
    page.locator('#notes').fill('999')
    page.locator('#run').click()
    assert 'MIDI番号' in page.locator('#status').inner_text() and page.locator('#result').is_hidden()
    page.locator('#inst').select_option('cello')
    assert page.locator('#length').input_value()=='690'
    page.locator('#reset').click()
    assert '9 / 9 音' in page.locator('#stats').inner_text()
    with page.expect_download() as d:
        page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['path'])==9 and data['failure']==-1 and abs(data['distance']-286.7991844792326)<1e-7
    assert not errors and not network,(errors,network)
    browser.close()
print('Chromium: initial, mobile width, edit invalidation, no path, invalid input, preset, reset, JSON download, no page error / HTTP requests passed')
