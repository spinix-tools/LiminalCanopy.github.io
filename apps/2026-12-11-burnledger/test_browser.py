from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['20','2','2']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#apply'); assert page.locator('#stats strong').all_text_contents()==['22','0','2']
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text()); assert data['low']==0 and data['high']==2
    page.fill('#passes','X,1,1,1,1,1'); assert page.locator('#out').is_hidden(); page.click('#run'); assert page.locator('#error').inner_text()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium sample, apply, JSON download, invalidation, invalid input, reset, 390px; no JS errors or HTTP requests')
