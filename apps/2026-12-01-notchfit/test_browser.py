from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':840},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '10.0 mm' in page.locator('#out').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    report=json.loads(Path(d.value.path()).read_text()); assert report['minimum']==100 and report['withinBudget']
    page.fill('#budget','9.9'); assert page.locator('#save').is_disabled(); page.click('#run'); assert '0.1 mm 超過' in page.locator('#out').inner_text()
    page.fill('#data','100,100,0,0,1\n100,120,5,10,1\n100,100,10,15,1');page.click('#run');assert '成立不能' in page.locator('#out').inner_text() and page.locator('#save').is_disabled()
    page.fill('#data','bad');page.click('#run');assert '5列' in page.locator('#out').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, JSON, budget, locked impossibility, invalid input, reset, 390px, no errors or HTTP: PASS')
