from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#ba button').count()==81
    print('sample:',page.locator('#summary').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text()); assert r['B']['dead']==[0,1] and r['delta']['j']==19 and r['delta']['a']==19
    page.locator('#bb button').nth(19).click(); assert page.locator('#b').input_value()==page.locator('#a').input_value()
    page.locator('#ba button').nth(0).click(); assert page.locator('#a').input_value().startswith('+')
    page.locator('#copy').click(); assert page.locator('#a').input_value()==page.locator('#b').input_value()
    page.locator('#b').fill('bad'); assert page.locator('#save').is_disabled() and page.locator('#error').inner_text()
    page.locator('#sample').click(); page.locator('#cb').fill(''); assert page.locator('#save').is_disabled()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: board clicks, clone, JSON, invalidation, reset, 390px, zero errors/HTTP requests passed')
    b.close()
