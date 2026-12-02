from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '200 mm' in page.locator('#result').inner_text()
    assert page.locator('#rows tbody tr').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['best']['score']==200 and sum(report['best']['used'])==2000
    page.locator('#lengths').fill('10,20');assert page.locator('#save').is_disabled()
    page.locator('button[type=submit]').click();assert '不足' in page.locator('#error').inner_text()
    page.locator('#reset').click();assert page.locator('#save').is_enabled()
    page.locator('#reorder').uncheck();page.locator('button[type=submit]').click();assert '1 通り' in page.locator('#result').inner_text()
    page.locator('#clearance').fill('201');page.locator('button[type=submit]').click();assert '届きません' in page.locator('#result').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('Chromium set_content: sample, JSON, invalidation, insufficient length, reset, fixed order, clearance, mobile overflow, no JS exceptions or HTTP requests PASS')
    b.close()
