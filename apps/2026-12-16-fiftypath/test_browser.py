from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#prob').inner_text()=='80.00%'
    assert page.locator('#best').inner_text()=='C 4点狙い'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#choose').select_option('0')
    assert '25点 / ミス0' in page.locator('#branches').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['best']==['C 4点狙い']
    page.locator('#horizon').fill('1');assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#calc').click();assert page.locator('#prob').inner_text()=='40.00%'
    page.locator('#miss').fill('2');page.locator('#calc').click();assert '失格' in page.locator('#branches').inner_text()
    page.locator('#actions').fill('bad');page.locator('#calc').click();assert page.locator('#error').inner_text() and page.locator('#results').is_hidden()
    page.locator('#actions').fill('<img src=x>,7:100');page.locator('#calc').click();assert page.locator('#best').inner_text()=='<img src=x>' and page.locator('img').count()==0
    page.locator('#reset').click();assert page.locator('#prob').inner_text()=='80.00%'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: sample, what-if, JSON, horizon, elimination, invalidation, invalid input, HTML escaping, reset, 390px, no JS errors/HTTP: PASS')
