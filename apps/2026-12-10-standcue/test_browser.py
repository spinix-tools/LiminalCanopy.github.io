from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.on('request',lambda req:external.append(req.url) if req.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#badCount').inner_text()=='0'
    assert page.locator('#swapCount').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#capacity').fill('1');assert page.locator('#download').is_disabled()
    page.locator('#run').click();assert page.locator('#badCount').inner_text()=='3'
    with page.expect_download() as d:page.locator('#download').click()
    obj=json.loads(Path(d.value.path()).read_text());assert obj['plan']['bad']==3 and obj['input']['k']==1
    page.locator('#route').fill('x');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#download').is_disabled()
    page.locator('#reset').click();assert page.locator('#badCount').inner_text()=='0'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('Chromium HTML direct load, sample, capacity change, stale result, JSON download, invalid input, reset, 390px width passed; no JS errors or HTTP requests')
    browser.close()
