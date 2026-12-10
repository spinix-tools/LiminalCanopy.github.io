from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['1組','2組','3組']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    j=json.loads(Path(d.value.path()).read_text());assert len(j['certain'])==2 and len(j['possible'])==3
    page.locator('#lo').fill('3');assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert '確認' in page.locator('#status').inner_text()
    page.locator('#reset').click();page.locator('#lids').fill('L1,C,99,99');page.locator('#run').click();assert page.locator('#stats b').all_text_contents()==['0組','0組','0組']
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, JSON download, stale result, invalid input, zero matches, reset, 390px, no JS errors or HTTP requests')
