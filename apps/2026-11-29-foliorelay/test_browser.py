from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#rows tr').count()==4
    assert '3-4,7-8,12-13' in page.locator('#rows tr').first.inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#json').click()
    data=json.loads(d.value.path().read_text()); assert data['flagged']==3
    with page.expect_download() as d: page.locator('#tsv').click()
    assert '校正\t3-8,12\t3-4,7-8,12-13\t6\tYES' in d.value.path().read_text()
    page.locator('#order').fill('1-12,1'); assert page.locator('#json').is_disabled()
    page.locator('#run').click(); assert '重複' in page.locator('#status').inner_text()
    page.locator('#sample').click(); assert page.locator('#json').is_enabled()
    page.locator('#entries').fill('<img src=x onerror=alert(1)>\t1'); page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: inline HTML, 2 downloads, duplicate rejection, stale result, text safety, 390px, no JS errors/HTTP')
