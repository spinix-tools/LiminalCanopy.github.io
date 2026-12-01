from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#metrics strong').all_text_contents()==['要確認','3','3']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#fixed').click()
    assert page.locator('#metrics strong').all_text_contents()==['OK','なし','3']
    page.locator('#sample').click()
    page.locator('.step').nth(2).get_by_role('button',name='↑').click()
    assert page.locator('#metrics strong').first.inner_text()=='OK'
    page.locator('#add').click(); page.locator('.step select').last.select_option('top')
    assert page.locator('#metrics strong').first.inner_text()=='要確認'
    assert '対象値維持' in page.locator('#trace article').last.inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['regressions']==[4] and not data['ok']
    page.locator('.step').last.get_by_role('button',name='削除').click()
    assert page.locator('#metrics strong').first.inner_text()=='OK'
    page.locator('#clear').click(); assert page.locator('#steps select').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not [x for x in requests if x.startswith(('https:','http:'))],requests
    browser.close()
print('PASS: actual HTML via set_content, editing/reordering/deletion, download content, 390px layout, no JS errors or HTTP requests.')
