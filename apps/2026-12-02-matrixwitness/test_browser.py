from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; http=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:http.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='2 件'
    assert page.locator('#next').inner_text()=='A1 A2 B1'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#use').click()
    for k in ['A2','B1','B2']: page.locator('#observed').get_by_role('button',name=k,exact=True).click()
    page.locator('#add').click()
    assert page.locator('#count').inner_text()=='1 件' and '逆方向' in page.locator('#candidates').inner_text()
    with page.expect_download() as dl: page.locator('#export').click()
    assert json.loads(Path(dl.value.path()).read_text())['result']['hs']==[{'kind':'reverse','key':0}]
    page.locator('#history button').last.click(); assert page.locator('#count').inner_text()=='2 件'
    page.locator('#layout').fill('bad'); page.locator('#apply').click(); assert page.locator('#error').inner_text()
    page.locator('#layout').fill('K.\nKK'); page.locator('#apply').click(); assert page.locator('#count').inner_text()=='10 件'
    assert page.locator('#pressed').get_by_role('button',name='A2').is_disabled()
    assert page.locator('#observed').get_by_role('button',name='A2').is_enabled()
    page.locator('#add').click(); assert page.locator('#error').inner_text()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not http,(errors,http)
    browser.close()
print('PASS: Chromium interaction, download, invalid input, sparse layout, 390px, 0 JS errors, 0 HTTP requests')
