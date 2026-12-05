from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#compare').inner_text().endswith('（差額 70）')
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#stock').fill('40'); assert page.locator('#results').is_hidden()
    page.locator('#run').click(); assert '450' in page.locator('#compare').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(d.value.path().read_text())['cost']==450
    page.locator('#stock').fill(''); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#results').is_hidden()
    page.locator('#reset').click(); assert page.locator('#results').is_visible()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    b.close()
print('Chromium HTML, input, invalidation, download, validation, reset, mobile, no HTTP/page errors: PASS')
