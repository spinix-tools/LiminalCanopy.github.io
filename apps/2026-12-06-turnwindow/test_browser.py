from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['1箇所','0箇所','4ページ']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text()); assert r['best']['bad']==0 and r['best']['pages']==4
    page.locator('#extra').fill('0'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#stats b').all_text_contents()==['1箇所','1箇所','3ページ']
    page.locator('#data').fill('A,2,3,0'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#out').is_hidden()
    page.locator('#data').fill('<img src=x onerror=alert(1)>,2,0,0'); page.locator('#run').click(); assert page.locator('#pages img').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    b.close()
print('PASS: Chromium UI, sample, budget, invalid input, HTML escaping, JSON download, 390px, zero external requests/errors')
