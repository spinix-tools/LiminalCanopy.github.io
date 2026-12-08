from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#nominal').inner_text()=='+20 cm'
    assert page.locator('#worst').inner_text()=='-10 cm'
    assert page.locator('#tolerance').inner_text()=='10 cm'
    assert page.locator('#audit tr').count()==15
    page.locator('#error').fill('10'); assert page.locator('#worst').inner_text()=='0 cm'
    page.locator('#v00').fill(''); assert page.locator('#save').is_disabled(); assert page.locator('#audit tr').count()==0
    page.locator('#reset').click(); assert page.locator('#save').is_enabled()
    # real pointer drag from P5 centre, then reset
    c=page.locator('[data-i="3"] circle').bounding_box(); x=c['x']+c['width']/2;y=c['y']+c['height']/2
    page.mouse.move(x,y);page.mouse.down();page.mouse.move(x,y+32,steps=5);page.mouse.up()
    assert int(page.locator('#v32').input_value())>260
    page.locator('#standard').click();assert page.locator('#notice').inner_text().startswith('指定範囲の全ずれ')
    page.locator('#reset').click()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['analysis']['worst']==-10 and len(data['rows'])==6
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: Chromium input, slider, reset, standard, pointer drag, JSON download, 390px layout; zero JS errors / external HTTP requests')
