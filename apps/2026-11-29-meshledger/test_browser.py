from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((p/'index.html').read_text()); assert page.locator('#metrics strong').all_text_contents()==['2','1','1','1']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.click('#export')
    assert json.loads(Path(dl.value.path()).read_text())['stats']['kept']==2
    text=b'solid t\nfacet normal 0 0 1\nouter loop\nvertex 0 0 0\nvertex 1 0 0\nvertex 0 1 0\nendloop\nendfacet\nendsolid t'
    for field in ['before','after']: page.locator('#'+field).set_input_files({'name':'test.stl','mimeType':'application/octet-stream','buffer':text})
    assert page.locator('#results').is_hidden();page.click('#run');page.wait_for_selector('#results',state='visible');assert page.locator('#metrics strong').all_text_contents()==['1','0','0','0']
    page.locator('#after').set_input_files({'name':'bad.stl','mimeType':'application/octet-stream','buffer':b'bad'});page.click('#run');page.wait_for_selector('#status.error');assert page.locator('#results').is_hidden()
    page.click('#demo');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external);browser.close()
print('Chromium: demo, upload, invalid input, stale state, JSON download, 390px, no page errors or HTTP requests passed')
