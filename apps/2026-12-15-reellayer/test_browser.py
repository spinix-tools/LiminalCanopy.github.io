from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#amount').inner_text()=='83.09 m'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#mainLen').fill('500'); assert page.locator('#result').is_hidden()
    page.get_by_role('button',name='計算する').click(); assert '上糸だけ' in page.locator('#status').inner_text()
    page.locator('#testAfter').fill('39');page.get_by_role('button',name='計算する').click();assert page.locator('#result').is_hidden()
    page.locator('#reset').click();assert '希望範囲内' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['fit'] and abs(data['result']['finalGap']-1.5)<1e-8
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: sample, invalidation, infeasible, invalid, reset, JSON download, mobile overflow, 0 JS errors, 0 HTTP requests')
