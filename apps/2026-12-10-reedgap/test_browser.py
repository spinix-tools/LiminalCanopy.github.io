from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.item').count()==3
    assert '60.00%' in page.locator('#ceiling').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert report['counts']=={'ok':1,'uncertain':1,'short':1,'overlap':0}
    page.locator('#switches').fill('4,3,1,2'); assert page.locator('#save').is_disabled();page.locator('#run').click();assert '演奏重複' in page.locator('.item').inner_text()
    page.locator('#tempo').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#reset').click();assert page.locator('.item').count()==3
    page.locator('#speed').evaluate("e=>{e.value=50;e.dispatchEvent(new Event('input'))}");assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('.item.ok').count()==0 # status on heading
    assert page.locator('h3.ok').count()==3
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, JSON download, overlap, invalid input, reset, speed, mobile width; no JS exceptions or HTTP requests')
