from pathlib import Path
from playwright.sync_api import sync_playwright
import json, base64
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#variants').inner_text()=='2'
    assert page.locator('#sensitive').inner_text()=='1'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#direction').select_option('ltr')
    assert page.locator('#reversed').inner_text()=='1'
    page.locator('#reset').click()
    box=page.locator('rect[data-id="1"]').bounding_box()
    page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
    page.mouse.down();page.mouse.move(box['x']+box['width']/2,box['y']-20,steps=5);page.mouse.up()
    assert not page.locator('#rows').input_value().startswith('66,18,')
    page.locator('#reset').click()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['report']['variants'])==2 and data['boxes'][0]['x']==66
    page.locator('#rows').fill('0,0,1,1')
    assert page.locator('#save').is_disabled() and page.locator('#variants').inner_text()=='—'
    page.locator('#reset').click();page.locator('#add').click();assert len(page.locator('#rows').input_value().splitlines())==5
    page.locator('#image').set_input_files({'name':'pixel.png','mimeType':'image/png','buffer':base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jG1sAAAAASUVORK5CYII=')})
    page.wait_for_function("!document.getElementById('bg').hidden && document.getElementById('bg').naturalWidth===1")
    page.locator('#clearImage').click();assert page.locator('#bg').evaluate('(e)=>e.hidden')
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: sample, direction, drag, JSON, invalidation, add, image load/clear, mobile width; JS errors=0, HTTP requests=0')
