from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#reachable').inner_text()=='1/2',page.locator('#status').inner_text()
    assert page.locator('#sequence').inner_text()=='4'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#next').click();assert '1/1' in page.locator('#stateLabel').inner_text()
    page.locator('#matrix button').nth(1).click();assert '到達不能' in page.locator('#detail').inner_text()
    page.select_option('#parity','same');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#sequence').inner_text()=='3 4'
    with page.expect_download() as d: page.locator('#save').click()
    saved=json.loads(Path(d.value.path()).read_text());assert saved['matrix'][0][0]['throws']==[3,4]
    page.fill('#a','22');page.locator('#run').click();assert '異なります' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.fill('#a','333333333333');page.fill('#b','333333333333');page.locator('#run').click();assert page.locator('#reachable').inner_text()=='144/144';assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium (local HTML via set_content): sample, phase selection, step, parity, export, error, reset, 12x12 matrix, mobile width; no JS errors or HTTP requests')
