from pathlib import Path
from playwright.sync_api import sync_playwright
import json
html=Path(__file__).with_name('index.html').read_text()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(html)
    assert page.locator('#strict').inner_text()=='255'
    assert page.locator('#conditional').inner_text()=='300'
    assert page.locator('#dx').input_value()=='4'
    assert page.locator('#dy').input_value()=='51'
    page.locator('#mode').select_option('conditional')
    assert page.locator('#export').is_disabled()
    page.locator('#run').click()
    assert page.locator('#dx').input_value()=='1'
    assert '条件付きのみ' in page.locator('#detail').inner_text()
    with page.expect_download() as d:page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['selected']=={'x':1,'y':51,'status':1}
    page.locator('#dx').fill('999');page.locator('#dy').click()
    assert page.locator('#export').is_disabled()
    page.locator('#map').click(position={'x':5,'y':5})
    assert '不可' in page.locator('#detail').inner_text()
    page.locator('#w').fill('2');page.locator('#run').click()
    assert '範囲外' in page.locator('#error').inner_text()
    page.locator('#reset').click()
    assert page.locator('#strict').inner_text()=='255'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('Chromium: initial, conditional, invalidation, JSON, invalid offset, map click, invalid input, reset, 390px, no JS errors or HTTP requests: PASS')
    browser.close()
