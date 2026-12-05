from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='4/5'
    assert page.locator('#minimum').inner_text()=='2'
    assert page.locator('#badCount').inner_text()=='1'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as download:
        page.click('#export')
    data=json.loads(Path(download.value.path()).read_text())
    assert len(data['groups'])==2 and data['rows'][3]['g'] is None
    page.fill('#data','-20,-4')
    assert page.locator('#result').is_hidden() and page.locator('#export').is_disabled()
    page.click('#run'); assert page.locator('#minimum').inner_text()=='1'
    page.fill('#data','-10,-20'); page.click('#run')
    assert page.locator('#error').inner_text() and page.locator('#result').is_hidden()
    page.click('#reset'); assert page.locator('#count').inner_text()=='4/5'
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close()
print('PASS: HTML via set_content, calculation, JSON download, invalidation, invalid input, reset, 390px, zero JS errors/HTTP requests')
