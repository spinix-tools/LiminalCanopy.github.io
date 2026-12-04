from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':960},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '0 区間' in page.locator('#stats .stat').nth(0).inner_text()
    assert '6 区間' in page.locator('#stats .stat').nth(1).inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    initial=page.locator('#draft').input_value()
    page.locator('#candidates button').first.click()
    assert page.locator('#draft').input_value()!=initial
    page.locator('#undo').click(); assert page.locator('#draft').input_value()==initial
    page.locator('#lockmode').check(); page.locator('#grid button').first.click(); assert page.locator('#grid button').first.evaluate("e=>e.classList.contains('locked')")
    page.locator('#lockmode').uncheck(); page.locator('#grid button').first.click(); assert page.locator('#draft').input_value()==initial
    with page.expect_download() as dl: page.locator('#export').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['period']['score']==[0,6,6] and data['locks']==[0] and all((r['x'],r['y'])!=(0,0) for r in data['candidates'])
    page.locator('#draft').fill('10\n0'); assert page.locator('#export').is_disabled() and page.locator('#error').inner_text()
    page.locator('#plain').click(); assert '0 区間' in page.locator('#stats .stat').nth(1).inner_text()
    page.locator('#sample').click(); page.locator('#periodic').uncheck(); assert page.locator('#grid .bad').count()==0
    page.locator('#periodic').check(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.locator('#draft').fill(('01'*16+'\n'+'10'*16+'\n')*16); assert page.locator('#grid button').count()==1024 and page.locator('#export').is_enabled()
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: set_content, sample, apply/undo, lock, JSON download, invalid input, mode switch, 390px, 32x32, zero page errors/HTTP requests: PASS')
