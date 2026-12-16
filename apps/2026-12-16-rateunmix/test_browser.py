from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text()=='共通の歩度あり'
    assert '8.500 〜 11.500' in page.locator('#ranges').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    obj=json.loads(Path(d.value.path()).read_text()); assert obj['result']['wear']==[8.5,11.5] or all(abs(a-b)<1e-8 for a,b in zip(obj['result']['wear'],[8.5,11.5]))
    page.click('#weak'); assert '共通の歩度あり'==page.locator('#status').inner_text()
    print('Weak:',page.locator('#ranges').inner_text(),page.locator('#next p').inner_text())
    page.click('#bad'); assert page.locator('#status').inner_text()=='共通の歩度なし'
    with page.expect_download() as d: page.click('#save')
    assert json.loads(Path(d.value.path()).read_text())['result'] is None
    page.locator('#data').fill('25,0,0');assert page.locator('#save').is_disabled();assert page.locator('#ranges').inner_text()==''
    page.click('#run');assert '時間0〜24' in page.locator('#status').inner_text()
    page.click('#sample');assert page.locator('#save').is_enabled()
    print('Strong:',page.locator('#ranges').inner_text(),page.locator('#next p').inner_text())
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample/weak/inconsistent, JSON x2, invalidation, bad input, reset, 390px; JS errors 0, HTTP requests 0: PASS')
    browser.close()
