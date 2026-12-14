from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#before .slot').count()==512
    assert page.locator('#after .slot').count()==512
    assert page.locator('#metrics strong').all_text_contents()==['9','3','13']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['solution']=={'starts':[1,13,25,40,64],'changed':3,'distance':13}
    page.locator('#input').fill('A,1,10,1\nB,5,10,1'); assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert '配置できません' in page.locator('#status').inner_text(); assert page.locator('#after .slot').count()==0
    page.locator('#input').fill('bad'); page.locator('#run').click(); assert page.locator('#export').is_disabled()
    page.locator('#input').fill('<img src=x onerror=alert(1)>,1,2,0'); page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, export, stale result, infeasible, invalid, text escaping, mobile width passed; 0 JS errors, 0 HTTP requests.')
