from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '20 cm' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as event: page.click('#save')
    data=json.loads(Path(event.value.path()).read_text());assert data['buy']==20 and data['baseline']==240
    page.fill('#stock','red,0');assert page.locator('#save').is_disabled() and page.locator('#result').is_hidden()
    page.click('#run');assert page.locator('#status').get_attribute('class')=='error'
    page.click('#sample');assert '20 cm' in page.locator('#result').inner_text()
    page.fill('#stock','a,0\nb,0\nx,20');page.fill('#needs','A,a,10,x:1\nB,b,10,x:1');page.click('#run');assert '10 cm' in page.locator('.stat').nth(1).inner_text()
    page.uncheck('#distinct');page.click('#run');assert '0 cm' in page.locator('.stat').nth(1).inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium sample, JSON download, validation, invalidation, distinct toggle, mobile overflow, no JS errors or external HTTP')
