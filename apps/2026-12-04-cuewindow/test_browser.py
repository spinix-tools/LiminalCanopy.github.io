from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['1','4/4','0']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#bad').click()
    assert page.locator('#metrics strong').all_text_contents()==['3','4/5','1']
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['placed']==4 and len(data['jobs'])==5
    page.locator('#input').fill('bad');assert page.locator('#results').is_hidden()
    page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#input').fill('<img src=x onerror=alert(1)>\tx\t0\t0\t5\t1');page.locator('#run').click()
    assert page.locator('#rows img').count()==0 and '<img' in page.locator('#rows').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML loaded in Chromium, sample/recovery, infeasible, JSON, invalidation, invalid input, escaped text, 390px, zero page errors/HTTP requests')
