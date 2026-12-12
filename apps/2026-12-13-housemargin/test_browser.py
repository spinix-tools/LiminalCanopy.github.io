from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#outcomes button').count()==4
    page.get_by_role('button',name='赤 2点',exact=True).click()
    assert '赤 2点' in page.locator('#example').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as download: page.locator('#save').click()
    report=json.loads(Path(download.value.path()).read_text())
    assert [o['score'] for o in report['outcomes']]==[-1,0,1,2]
    page.get_by_label('R1 下限',exact=True).fill('200')
    assert page.locator('#save').is_disabled() and page.locator('#outcomes button').count()==0
    page.locator('#sample').click()
    page.locator('#clear').click()
    assert page.locator('#outcomes button').inner_text()=='0–0（ブランク）'
    page.locator('#addR').click()
    assert page.locator('#outcomes button').inner_text()=='赤 1点'
    page.get_by_label('R1 を削除').click()
    assert page.locator('#outcomes button').inner_text()=='0–0（ブランク）'
    page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, selection, JSON, invalidation, reset, add/delete, 390px; 0 JS exceptions / HTTP requests')
