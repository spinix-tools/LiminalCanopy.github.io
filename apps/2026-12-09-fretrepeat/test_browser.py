from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('tbody tr').count()==4
    assert page.locator('tbody tr').first.inner_text().endswith('範囲内\t改善')
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as info: page.click('#save')
    d=json.loads(Path(info.value.path()).read_text()); assert d['count']==9 and d['rows'][0]['B']==[2,5]
    page.fill('#tol','3'); assert page.locator('#save').is_disabled(); page.click('#run'); assert '未決' in page.locator('tbody tr').first.inner_text()
    page.fill('#data','A,1,1,,0,0'); page.click('#run'); assert 'エラー' in page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#clear'); assert page.locator('#data').input_value()==''; page.click('#demo'); assert page.locator('tbody tr').count()==4
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium demo, JSON download, invalidation, invalid input, clear/reset, 390px viewport; no JS exceptions or HTTP requests')
