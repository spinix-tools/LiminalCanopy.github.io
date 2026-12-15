from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '5 → 1' in page.locator('#summary').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['result']['after']==1
    page.locator('#courses').fill('A Z'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert 'ID' in page.locator('#status').inner_text()
    page.locator('#reset').click(); assert '5 → 1' in page.locator('#summary').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Browser: audit, invalidation, invalid input, reset, JSON download, 390px, 0 JS errors / HTTP requests PASS')
    b.close()
