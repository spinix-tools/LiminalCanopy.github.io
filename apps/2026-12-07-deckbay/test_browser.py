from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':920},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['240','240','180']
    assert '10.00mm超過' in page.locator('#result').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text())
    assert data['low']['cards']==240 and data['high']['cards']==180 and data['lowPlanHighOverflow']==[1000,-400]
    page.locator('#decks').fill('bad'); assert page.locator('#save').is_disabled() and page.locator('#result').inner_text()==''
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('.metric strong').all_text_contents()==['240','240','180']
    page.locator('#decks').fill('<img src=x onerror=alert(1)>,1,2,2,1,1,1'); page.locator('#run').click(); assert page.locator('#result img').count()==0 and 'onerror' in page.locator('#result').inner_text()
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, sample, export, invalidation, rejection, reset, literal text, mobile width: PASS; no JS errors or HTTP requests')
