from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '全区間' in page.locator('#status').inner_text()
    assert page.locator('#rows tr').count()==3
    assert '違反 2箇所' in page.locator('#baseline').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert [x['n'] for x in data['plan']['items']]==[104,108,104]
    page.locator('#tol').fill('3');assert not page.locator('#result').is_visible();page.locator('#run').click();assert '参考' in page.locator('#status').inner_text()
    page.locator('#zones').fill('1,10,10,2,0,0\n1,10,10,2,1,0');page.locator('#run').click();assert '接続できません' in page.locator('#status').inner_text()
    page.locator('#zones').fill('<script>alert(1)</script>');page.locator('#run').click();assert '確認' in page.locator('#status').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: same HTML via set_content, default, JSON download, stale reset, tolerance fallback, impossible, invalid, mobile, zero JS errors / HTTP requests')
