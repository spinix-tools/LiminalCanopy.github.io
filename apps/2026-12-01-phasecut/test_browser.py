from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1150,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '0 本' in page.locator('#out').inner_text()
    assert '7200 mm' in page.locator('#out').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    obj=json.loads(Path(d.value.path()).read_text()); assert obj['result']['fresh']==0 and obj['result']['used']==7200
    page.locator('#rolls').fill('10000,0,N'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '1 本' in page.locator('#out').inner_text()
    page.locator('#rolls').fill('1,0,E'); page.locator('#run').click(); assert '裁断できません' in page.locator('#status').inner_text()
    page.locator('#pieces').fill('1,999'); page.locator('#run').click(); assert '範囲が不正' in page.locator('#status').inner_text()
    page.locator('#sample').click(); assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium sample, download, stale result, new roll, infeasible, invalid, reset, mobile; JS errors/HTTP requests 0')
