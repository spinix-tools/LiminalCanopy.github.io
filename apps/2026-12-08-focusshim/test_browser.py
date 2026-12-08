from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '1.6 mm' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['plan']['worst']==16
    page.fill('#rows','A, 40, 1, 0'); assert page.locator('#out').is_hidden()
    page.click('#run'); assert '解なし' in page.locator('#status').inner_text()
    page.fill('#rows','A, 18, 0.22, 0'); page.click('#run'); assert '小数1桁' in page.locator('#status').inner_text()
    page.fill('#rows','<img src=x onerror=alert(1)>, 18, 0, 0'); page.click('#run'); assert page.locator('#body img').count()==0
    page.click('#reset'); assert '1.6 mm' in page.locator('#metrics').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium sample, JSON download, invalidation, infeasible, bad input, inert HTML, reset, 390px, 0 errors/HTTP requests: PASS')
