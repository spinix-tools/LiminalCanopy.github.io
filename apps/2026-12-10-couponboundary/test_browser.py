from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda req:external.append(req.url) if req.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '1,501' in page.locator('#metrics').inner_text()
    assert '549' in page.locator('#metrics').inner_text()
    page.locator('#inspect').fill('5000')
    assert '4,000円' in page.locator('#traceA').inner_text()
    assert '4,500円' in page.locator('#traceB').inner_text()
    with page.expect_download() as event: page.locator('#download').click()
    with open(event.value.path(),newline='') as f: rows=list(csv.DictReader(f))
    assert len(rows)==2001 and rows[500]['B_minus_A']=='500'
    page.locator('#hi').fill('1000000'); assert page.locator('#results').is_hidden()
    page.locator('#run').click(); assert '20,000' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#results').is_visible()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium HTML direct load, inputs, traces, CSV 2,001 rows, validation/reset, 390px, no JS errors or HTTP requests: PASS')
