from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '追加計 420 g' in page.locator('#results').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.locator('[id="1g"]').fill('0')
    assert page.locator('#download').is_disabled()
    page.locator('[id="2g"]').fill('0')
    page.get_by_role('button',name='配合を計算').click()
    assert '成立する案がありません' in page.locator('#results').inner_text()
    page.locator('#reset').click()
    with page.expect_download() as d:
        page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['robust']['a']==140
    page.locator('[id="0lo"]').fill('90');page.get_by_role('button',name='配合を計算').click()
    assert '確認してください' in page.locator('#results').inner_text() and page.locator('#download').is_disabled()
    page.locator('#reset').click();page.set_viewport_size({'width':1150,'height':900});page.screenshot(path=str(root/'desktop.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: initial, invalidation, infeasible, reset, actual JSON download, invalid inputs, mobile overflow; 0 JS errors / HTTP requests')
