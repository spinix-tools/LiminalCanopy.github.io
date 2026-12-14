from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '許容内 1件' in page.locator('#out').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['t']==-100 and data['best']['q']==60 and data['feasible']==1
    page.locator('#total').fill('-10.12');assert page.locator('#save').is_disabled()
    page.get_by_role('button',name='候補を計算').click();assert '小数第1位' in page.locator('#out').inner_text()
    page.locator('#resetBtn').click();assert page.locator('#save').is_enabled()
    page.locator('#diff').fill('200');page.get_by_role('button',name='候補を計算').click();assert '候補なし' in page.locator('#out').inner_text()
    page.locator('#resetBtn').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium: sample, JSON download, invalid input, stale result, infeasible, reset, 390px viewport; 0 JS errors / HTTP requests')
