from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#minimum').inner_text()=='8 mm'
    assert '指定上限内' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#cap').fill('7'); assert page.locator('#output').is_hidden(); page.locator('#run').click()
    assert '指定上限では' in page.locator('#status').inner_text()
    with page.expect_download() as dl: page.locator('#save').click()
    with open(dl.value.path(),newline='') as f: rows=list(csv.DictReader(f))
    assert len(rows)==4 and rows[1]['shift_mm']=='-8' and rows[1]['within_limit']=='0'
    page.locator('#data').fill('80,80,0,0,0\n90,104,4,6,1\n90,92,10,12,0\n80,80,0,0,1');page.locator('#run').click();assert '移動量を増やしても' in page.locator('#status').inner_text()
    assert page.locator('#output').is_hidden()
    page.locator('#data').fill('<script>alert(1)</script>');page.locator('#run').click();assert '整数5項目' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#minimum').inner_text()=='8 mm'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: direct HTML load, sample, limit, stale result, CSV download, locked infeasibility, invalid input, reset, mobile width, zero JS errors/external HTTP')
