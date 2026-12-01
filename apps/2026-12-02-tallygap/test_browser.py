from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '販売候補 0, 2 個' in page.locator('#out').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#cash').fill('2001'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '整合候補なし' in page.locator('#out').inner_text()
    page.locator('#tol').fill('1');page.locator('#run').click();assert '整合候補あり' in page.locator('#out').inner_text()
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text());assert data['cash']==2001 and data['tol']==1 and data['result']['possible']
    page.locator('#add').click();assert page.locator('.item').count()==4
    page.locator('.item button').last.click();assert page.locator('.item').count()==3
    page.locator('.item input[data-k=price]').first.fill('0');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, edits, tolerance, download, add/delete, validation, 390px, no JS errors or HTTP requests')
