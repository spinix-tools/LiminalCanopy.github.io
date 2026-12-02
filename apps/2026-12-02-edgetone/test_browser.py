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
    initial=page.locator('#result p').first.inner_text(); print(initial)
    assert '合計色差' in initial
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#add').click(); assert page.locator('.board').count()==5 and page.locator('#save').is_disabled()
    page.get_by_role('button',name='板 5 を削除').click(); assert page.locator('.board').count()==4
    page.get_by_role('checkbox').first.uncheck(); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#save').is_enabled()
    with page.expect_download() as dl: page.locator('#save').click()
    out=json.loads(Path(dl.value.path()).read_text()); assert len(out['best']['path'])==4 and not out['boards'][0]['rot']
    assert all(p['r']==0 for p in out['best']['path'] if p['i']==0)
    page.locator('input[type=color]').first.evaluate("e=>{e.value='#000000';e.dispatchEvent(new Event('input'))}"); assert page.locator('#save').is_disabled()
    page.locator('#sample').click(); assert page.locator('#result p').first.inner_text()==initial
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close(); print('Chromium: sample/add/remove/rotation/color edit/JSON/reset/mobile/no external HTTP/no JS error OK')
