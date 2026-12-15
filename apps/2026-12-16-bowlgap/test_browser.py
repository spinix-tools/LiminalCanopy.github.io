from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
import io
base = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 1100, 'height': 1000}, accept_downloads=True)
    errors, remote = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: remote.append(r.url) if r.url.startswith(('http:', 'https:')) else None)
    page.set_content((base/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#count').inner_text() == '100'
    assert page.locator('#range').inner_text() == '157–157'
    page.screenshot(path=str(base/'desktop.png'), full_page=False)
    with page.expect_download() as event:
        page.locator('#save').click()
    rows=list(csv.reader(io.StringIO(Path(event.value.path()).read_text())))
    assert len(rows)==101 and len(rows[0])==21 and all(row[-1]=='157' for row in rows[1:])
    page.locator('#t9').fill('0')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('#count').inner_text()=='0'
    page.locator('#sample').click()
    page.locator('#r9').fill('10 7 4')
    page.locator('#run').click()
    assert 'Illegal frame' in page.locator('#message').inner_text()
    page.locator('#sample').click()
    page.locator('#clear').click()
    assert page.locator('#count').inner_text()=='4,356'
    page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not remote,(errors,remote)
    browser.close()
print('PASS: identical HTML loaded with set_content, inputs, invalid/zero matches, CSV, mobile width, no JS errors or HTTP requests')
