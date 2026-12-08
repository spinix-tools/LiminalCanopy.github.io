from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
import tempfile
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':920},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert page.locator('#count').inner_text()=='8'
    assert page.locator('#body tr').count()==40
    assert page.locator('#body tr.event').count()==8
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#advance').click(); assert '1 / 40' in page.locator('#progress').inner_text()
    page.locator('#prev').click(); assert '0 / 40' in page.locator('#progress').inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    with tempfile.TemporaryDirectory() as td:
        dest=Path(td)/'result.csv';d.value.save_as(str(dest))
        with dest.open() as f: data=list(csv.DictReader(f))
        assert len(data)==40 and data[-1]['stitches']=='64'
        assert all(x['protected']=='0' for x in data if x['change']!='0')
    page.locator('#blocked').fill('1-40');assert page.locator('#output').is_hidden()
    page.locator('button[type=submit]').click();assert '不足 8 回' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#output').is_visible()
    page.locator('#target').fill('63');page.locator('button[type=submit]').click();assert '割り切れません' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('Chromium set_content: sample, progress/undo, CSV, infeasible, invalid, reset, mobile overflow, no page errors / HTTP requests — PASS')
    browser.close()
