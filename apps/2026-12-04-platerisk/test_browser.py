from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '275.8' in page.locator('#results').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#capacity').fill('1'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('.plate').count()==6
    page.locator('#capacity').fill('0'); page.locator('#run').click(); assert page.locator('#error').inner_text(); assert page.locator('#save').is_disabled()
    page.locator('#sample').click()
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert abs(report['expected']-275.8494152989317)<1e-8
    page.locator('#parts').fill('<img src=x onerror=alert(1)>\t10\t0');page.locator('#run').click();assert page.locator('#results img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, changed capacity, invalid input, download, escaped labels, mobile layout; zero JS errors and HTTP requests')
