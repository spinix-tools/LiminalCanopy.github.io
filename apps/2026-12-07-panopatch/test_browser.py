from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#list').inner_text()=='96.0°,  312.0°'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['add']==[960,3120]
    page.locator('#apply').click();assert page.locator('#list').inner_text()=='追加不要'
    page.locator('#angles').fill('360');assert page.locator('#export').is_disabled()
    page.locator('#run').click();assert '方位は最大' in page.locator('#message').inner_text()
    page.locator('#angles').fill('');page.locator('#run').click();assert page.locator('#apply').is_enabled()
    page.locator('#sample').click();assert '96.0' in page.locator('#list').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium HTML direct load, export, apply, invalid input, empty input, reset, mobile width; 0 errors / 0 HTTP requests: PASS')
