from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#cards .big').all_text_contents()==['22 秒','26 秒']
    assert '最終予備時間が不足' in page.locator('#cards').inner_text()
    page.locator('#apply').click()
    assert page.locator('#initial').input_value()=='26'
    assert page.locator('#cards strong').all_text_contents()==['成立','成立']
    with page.expect_download() as dl: page.locator('#download').click()
    data=json.loads(dl.value.path().read_text()); assert data['delay']['minimum']==26 and data['delay']['ok']
    page.locator('#initial').fill('5'); assert page.locator('#results').is_hidden() and page.locator('#download').is_disabled()
    page.locator('#moves').fill('5 0');page.locator('#bonus').fill('10');page.locator('button[type=submit]').click()
    assert '第1手で時間切れ' in page.locator('#cards').inner_text() and '以後は仮計算' in page.locator('#rows').inner_text()
    page.locator('#moves').fill('<img src=x onerror=alert(1)>');page.locator('button[type=submit]').click()
    assert page.locator('#error').inner_text() and page.locator('#results').is_hidden()
    page.locator('#sample').click();assert page.locator('#cards .big').all_text_contents()==['22 秒','26 秒']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests, (errors,requests)
    b.close();print('PASS: Chromium sample, apply, JSON, invalidation, flag, invalid input, reset, 390px, 0 external HTTP(S), 0 JS exceptions')
