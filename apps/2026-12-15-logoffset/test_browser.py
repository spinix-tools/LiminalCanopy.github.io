from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, io
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#best').inner_text()=='4'
    assert page.locator('#base').inner_text()=='0'
    assert page.locator('#choice').input_value()=='-540'
    assert page.locator('#pairs tr').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#tol').fill('1');assert page.locator('#out').is_hidden()
    page.locator('#run').click();assert page.locator('#ties').inner_text()=='3'
    page.locator('#choice').select_option('0');assert page.locator('#pairs tr').count()==0
    with page.expect_download() as event:page.locator('#csv').click()
    rows=list(csv.DictReader(io.StringIO(Path(event.value.path()).read_text())))
    assert len(rows)==1441 and [int(r['offset_minutes']) for r in rows if r['matches']=='4']==[-541,-540,-539]
    page.locator('#a').fill('JA1ABC,20M,FT8,0');page.locator('#run').click();assert page.locator('#out').is_hidden() and '形式' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#range').fill('0');page.locator('#run').click();assert page.locator('#ties').inner_text()=='0'
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: Chromium HTML direct load, sample, ties, invalidation, manual selection, CSV download, rejection, reset, 390px; 0 JS errors, 0 external HTTP requests')
