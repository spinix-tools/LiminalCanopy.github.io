from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#summary').inner_text().split() == ['観測点','5/5','誤差変化区間','2','最終誤差','0']
    assert '途中に誤差' in page.locator('#report').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['changed']==2 and data['final']==0
    page.locator('#o1').fill(''); assert not page.locator('#results').is_visible()
    page.locator('#audit').click(); assert '第2〜3項' in page.locator('#report').inner_text()
    page.locator('#o4').fill(''); page.locator('#audit').click(); assert '最終値は判定不能' in page.locator('#report').inner_text()
    page.locator('#o0').fill('10000'); page.locator('#audit').click(); assert not page.locator('#results').is_visible() and '9999' in page.locator('#error').inner_text()
    page.locator('#terms').fill('1 -2'); assert not page.locator('#practice').is_visible(); page.locator('#start').click(); assert '累計' in page.locator('#error').inner_text()
    page.locator('#terms').fill('6 -1'); page.locator('#start').click(); assert page.locator('#practice').is_visible()
    page.get_by_role('button',name='一 5',exact=True).click(); page.get_by_role('button',name='一 1',exact=True).click(); assert page.locator('#beadvalue').inner_text()=='6'
    page.locator('#record').click(); assert page.locator('#o0').input_value()=='6'
    page.get_by_role('button',name='選択 2',exact=True).click(); page.get_by_role('button',name='一 5',exact=True).click(); page.locator('#record').click(); page.locator('#audit').click(); assert '2/2' in page.locator('#summary').inner_text() and '誤差 0' in page.locator('#report').inner_text()
    page.locator('#sample').click(); page.locator('#audit').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, export, missing observations, invalid input, bead entry, mobile 390px PASS; JS errors=0, external HTTP=0')
