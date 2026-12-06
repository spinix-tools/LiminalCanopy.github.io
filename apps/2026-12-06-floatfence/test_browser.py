from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#total').inner_text()=='2'
    assert page.locator('#seams').inner_text()=='2'
    assert page.locator('#longest').inner_text()=='4'
    assert page.locator('.cell.flag').count()==8
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#wrapX').uncheck();assert page.locator('#total').inner_text()=='0'
    page.locator('#wrapX').check();page.locator('#face').select_option('front');assert page.locator('.cell.flag').count()==4
    with page.expect_download() as d:page.locator('#csv').click()
    data=Path(d.value.path()).read_text();assert 'front,weft,1,5,4,1' in data and 'back,weft,2,5,4,1' in data
    page.locator('#face').select_option('all');page.locator('#plain').click();assert page.locator('#total').inner_text()=='0'
    old=page.locator('#draft').input_value();page.locator('[data-pos="0"]').click();assert page.locator('#draft').input_value()[0]!=old[0]
    page.locator('#draft').fill('00\n00');assert page.locator('#longest').inner_text()=='∞' and page.locator('#total').inner_text()=='4'
    page.locator('#draft').fill('01\nX');assert page.locator('#csv').is_disabled() and page.locator('.cell').count()==0
    page.locator('#sample').click();page.locator('#limit').fill('0');assert page.locator('#save').is_disabled()
    page.locator('#limit').fill('3');assert page.locator('#total').inner_text()=='2'
    with page.expect_download() as d:page.locator('#save').click()
    assert Path(d.value.path()).read_text()==page.locator('#draft').input_value()+'\n'
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: initial, wrap, face, grid edit, infinite, invalid, CSV/TXT download, 390px, zero JS errors/HTTP requests: PASS')
