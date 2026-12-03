from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':920},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda req: requests.append(req.url) if req.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '間隔不足 1組' in page.locator('#status').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#apply').click(); assert '間隔不足 0組' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    obj=json.loads(Path(d.value.path()).read_text()); assert obj['s']==1.3 and obj['result']['feasible']
    page.locator('#w').fill('50'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '成立倍率なし' in page.locator('#status').inner_text(); assert page.locator('#apply').is_disabled()
    page.locator('#data').fill('<img src=x onerror=alert(1)>'); page.locator('#run').click(); assert '不正' in page.locator('#status').inner_text(); assert page.locator('img').count()==0
    page=browser.new_page(viewport={'width':390,'height':844}); page.on('pageerror',lambda e: errors.append(str(e))); page.on('request',lambda req: requests.append(req.url) if req.url.startswith(('http:','https:')) else None); page.set_content((p/'index.html').read_text()); assert '間隔不足 1組' in page.locator('#status').inner_text(); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('PASS: Chromium sample, apply, JSON download, stale state, infeasible, invalid markup, 390px layout; 0 page errors / HTTP requests')
