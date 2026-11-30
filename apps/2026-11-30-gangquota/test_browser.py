from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '5,440' in page.locator('#stats').inner_text()
    assert page.locator('#runs .run').count()==2
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['cost']==5440
    page.locator('#slots').fill('1');assert not page.locator('#output').is_visible()
    page.locator('#calc').click();assert '不可' in page.locator('#compare').inner_text();assert page.locator('#runs .run').count()==4
    page.locator('#qty').fill('<img src=x onerror=alert(1)>');page.locator('#calc').click();assert not page.locator('#output').is_visible();assert '正整数' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert '5,440' in page.locator('#stats').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: Chromium inline HTML, sample, JSON download, edits, infeasible single layout, invalid input, reset, mobile; 0 JS errors / HTTP requests')
