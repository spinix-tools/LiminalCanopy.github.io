from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text()=='振聴：ロン不可'
    assert page.locator('#trail tr').count()==7
    page.get_by_role('button',name='履歴 5',exact=True).click()
    assert page.locator('#status').inner_text()=='振聴制限なし'
    page.locator('#prev').click(); assert page.locator('#status').inner_text()=='自分の打牌待ち'
    page.locator('#next').click(); assert page.locator('#status').inner_text()=='振聴制限なし'
    page.locator('[data-sample="1"]').click(); assert page.locator('#status').inner_text()=='振聴制限なし'
    page.locator('[data-sample="2"]').click(); assert '立直後見逃し' in page.locator('#flags').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(d.value.path().read_text()); assert len(data['rows'])==7 and data['rows'][-1]['permanent']
    page.locator('#events').fill('pass <img src=x onerror=alert(1)>'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '1行目' in page.locator('#error').inner_text() and page.locator('#trail tr').count()==0
    page.locator('[data-sample="0"]').click(); page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: timeline, samples, previous/next, JSON download, invalid input, stale result reset, 390px, zero JS errors/HTTP requests: PASS')
    browser.close()
