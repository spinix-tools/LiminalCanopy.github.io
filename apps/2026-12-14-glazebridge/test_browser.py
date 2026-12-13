from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    page.on('request',lambda req:requests.append(req.url) if req.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#coverage').inner_text()=='4 / 5'
    assert page.locator('#minimum').inner_text()=='3 枚'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#budget').fill('3');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert page.locator('#coverage').inner_text()=='5 / 5'
    with page.expect_download() as d:page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['out']['covered']==5 and len(report['out']['picked'])==3
    page.locator('#excluded').fill('白土-透明1');page.locator('#run').click();assert page.locator('#minimum').inner_text()=='不可'
    page.locator('#excluded').fill('missing');page.locator('#run').click();assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
    page.locator('#records').fill('A\t<img src=x onerror=alert(1)>');page.locator('#excluded').fill('');page.locator('#run').click();assert page.locator('#picked').inner_text()=='<img src=x onerror=alert(1)>' and page.locator('img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, budget, stale result, download, exclusion, invalid input, literal HTML, 390px viewport; 0 JS errors / 0 HTTP requests')
