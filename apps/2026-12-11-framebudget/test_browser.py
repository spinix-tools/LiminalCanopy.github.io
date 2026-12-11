from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text().startswith('予備を確保')
    assert page.locator('#strip .frame').count()==24
    initial=page.locator('#score').inner_text(); manual=page.locator('#manualScore').inner_text()
    print('sample:',initial,manual,page.locator('#comparison').inner_text(),page.locator('#frontText').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#adopt').click();assert page.locator('#manualScore').inner_text()==initial
    with page.expect_download() as d:page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['manual']['feasible'] and data['manual']['score']==data['optimal']['score']
    page.locator('#reserve').fill('18');assert page.locator('#result').is_hidden();assert '不足' in page.locator('#status').inner_text()
    page.locator('#reserve').fill('20');assert '確認' in page.locator('#status').inner_text()
    page.locator('#reset').click();page.locator('#scenes input[type=number]').first.fill('99');assert page.locator('#result').is_hidden()
    page.locator('#reset').click();page.locator('#add').click();assert page.locator('#scenes tr').count()==7
    page.get_by_role('button',name='候補7 削除').click();assert page.locator('#scenes tr').count()==6
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium, plan/adopt/download, errors, add/remove/reset, 390px, no JS exceptions or external HTTP requests')
