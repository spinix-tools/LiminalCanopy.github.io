from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.sq').count()==64 and page.locator('#same').inner_text()=='3'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#ref').select_option('3'); assert page.locator('#raw').inner_text()=='2' and page.locator('#same').inner_text()=='1'
    page.locator('#sample2').click(); assert page.locator('#raw').inner_text()=='4' and page.locator('#same').inner_text()=='3'
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text()); assert r['summary']['matches']==[2,3,4] and r['rows'][0]['differences']==['キャスリング権']
    page.locator('#input').fill('bad'); assert page.locator('#save').is_disabled() and page.locator('#same').inner_text()=='—'
    page.locator('#run').click(); assert '1行目' in page.locator('#error').inner_text()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: samples, 64 squares, reference switch, JSON download, stale state, invalid input, 390px, zero JS errors and HTTP requests passed')
    b.close()
