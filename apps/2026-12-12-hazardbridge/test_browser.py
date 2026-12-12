from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['3','1','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    report=json.loads(Path(d.value.path()).read_text()); assert report['added']==['-11']
    page.click('#apply'); assert page.locator('.metric strong').all_text_contents()==['3','0','0']
    page.fill('#terms','1x-'); assert page.locator('#save').is_disabled(); page.click('#run'); assert page.locator('#error').inner_text()
    page.fill('#terms',''); page.click('#run'); assert page.locator('.metric strong').all_text_contents()==['0','0','0']
    page.click('#sample'); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, repair, invalid input, constant zero, download, 390px, no JS errors/network PASS')
