from pathlib import Path
from playwright.sync_api import sync_playwright
import json, io
from PIL import Image, ImageDraw
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '0.500 mm' in page.locator('#results').inner_text()
    assert '1.000 mm' in page.locator('#results').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text());assert r['a']['median']==.5 and r['b']['p90']==1 and r['b']['median']==.5
    page.locator('#mm').fill('0');assert page.locator('#save').is_disabled()
    page.locator('#demo').click();page.locator('#threshold').fill('0');assert page.locator('#save').is_disabled()
    page.locator('#demo').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    im=Image.new('RGB',(600,300),'white');draw=ImageDraw.Draw(im);draw.rectangle((40,100,559,109),fill='black');draw.rectangle((40,200,559,219),fill='black');f=io.BytesIO();im.save(f,format='PNG')
    page.locator('#file').set_input_files({'name':'test.png','mimeType':'image/png','buffer':f.getvalue()});page.wait_for_function("document.getElementById('source').textContent.includes('ローカル画像')")
    assert page.locator('#save').is_disabled()
    def mark(mode,points):
        page.locator('[data-mode='+mode+']').click(); box=page.locator('#view').bounding_box()
        for x,y in points: page.locator('#view').click(position={'x':x*box['width']/600,'y':y*box['height']/300})
    mark('scale',[(100,30),(300,30)]);mark('a',[(80,75),(520,135)]);mark('b',[(80,170),(520,235)])
    assert page.locator('#save').is_enabled()
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text());assert abs(r['a']['median']-.5)<.02 and abs(r['b']['median']-1)<.04
    assert not errors and not requests,(errors,requests)
    b.close();print('Chromium: sample, JSON download, invalid scale, threshold, reset, 390px layout, PNG upload, 6 clicks and recalibration passed; 0 JS errors/HTTP requests')
