from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1150,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '2/3' in page.locator('#status').inner_text()
    assert '途中不足 #2' in page.locator('#matrix').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#pick','2'); assert page.locator('#trace').inner_text().count('OK')==5
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['summary'][0]['extra']==3 and data['summary'][1]['extra']==2
    page.fill('#stock','カード\t33\t4\nコイン\t22\t2\n駒\t4\t0');assert page.locator('#out').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run');assert '3/3' in page.locator('#status').inner_text()
    page.fill('#steps','返却\tカード\t2\t4\t-1\t0');page.click('#run');assert '過剰返却' in page.locator('#matrix').inner_text() and '返却要修正' in page.locator('#metrics').inner_text()
    page.fill('#stock','x');page.click('#run');assert '入力エラー' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, trace selection, JSON download, re-audit, invalid return, invalid input, 390px overflow, zero page errors/HTTP requests passed')
