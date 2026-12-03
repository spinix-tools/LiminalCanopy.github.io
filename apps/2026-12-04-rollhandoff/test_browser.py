from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4/7' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#supplier-edge','top'); page.fill('#supplier-count','1000')
    assert page.locator('#save').is_disabled()
    page.get_by_role('button',name='照合する / Check').click()
    assert '7/7' in page.locator('#result').inner_text()
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['result']['pass'] and data['result']['pitch']==63
    page.fill('#supplier-coreOD','70'); page.get_by_role('button',name='照合する / Check').click()
    assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#reset'); assert '4/7' in page.locator('#result').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: HTML loaded in Chromium, sample, edit, recompute, JSON download, invalid input, reset, mobile width; 0 JS errors, 0 HTTP requests')
    browser.close()
