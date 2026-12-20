from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.result').count()==3
    assert page.locator('.safe').count()==2 and page.locator('.risk').count()==1
    page.click('#plus'); assert page.locator('.safe').count()==1 and page.locator('.risk').count()==1 and page.locator('.late').count()==1
    page.click('#minus'); assert page.locator('.safe').count()==2
    page.fill('#finale','UNKNOWN'); assert page.locator('#save').is_disabled() and page.locator('.result').count()==0
    page.click('#run'); assert '未登録' in page.locator('#error').inner_text()
    page.click('#sample'); assert page.locator('.result').count()==3
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['result']['rows'][0]['lo']==720
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.fill('#elapsed','31:00');page.click('#run');assert page.locator('.late').count()==3
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium mobile width, sample, delay controls, invalidation, validation, reset, JSON download, overdue, no JS errors or HTTP requests')
