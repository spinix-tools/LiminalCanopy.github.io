from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert 'Uncertain' in page.locator('#overall').inner_text()
    assert '52.500%' in page.locator('#results').inner_text()
    assert '57.500%' in page.locator('#results').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#e00').fill('0');page.locator('#e01').fill('0')
    assert 'Within' in page.locator('#overall').inner_text()
    page.locator('#v00').fill('3')
    assert 'Outside' in page.locator('#overall').inner_text()
    page.locator('#v00').fill('')
    assert page.locator('#download').is_disabled() and page.locator('#results').inner_text()==''
    assert page.locator('#error').inner_text()
    page.locator('#sample').click()
    with page.expect_download() as dl: page.locator('#download').click()
    d=json.loads(Path(dl.value.path()).read_text());assert d['status']=='uncertain' and d['inputs'][0]['v'][0]==220
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium: sample, boundary, outside, invalidation, reset, actual JSON download, 390px layout; 0 JS exceptions / 0 HTTP requests')
