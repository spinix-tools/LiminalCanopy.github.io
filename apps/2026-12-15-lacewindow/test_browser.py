from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '219.9' in page.locator('#summary').inner_text()
    assert page.locator('#diagram circle').count()==12
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('.candidate').nth(1).click()
    assert '217.5' in page.locator('#summary').inner_text()
    with page.expect_download() as event: page.locator('#save').click()
    data=json.loads(Path(event.value.path()).read_text()); assert data['r']['candidates'][0]['p']=='CCCCV'
    page.locator('#rules').fill('CCCCC'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '範囲外' in page.locator('#summary').inner_text()
    page.locator('#widths').fill('bad'); page.locator('#run').click(); assert page.locator('#error').inner_text(); assert page.locator('#save').is_disabled()
    page.locator('#reset').click(); assert '219.9' in page.locator('#summary').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium initial calculation, candidate selection, JSON download, edit invalidation, constraints, invalid input, reset, mobile width; 0 JS errors, 0 HTTP requests.')
