from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile, xml.etree.ElementTree as ET, base64
from PIL import Image
from io import BytesIO
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#details').inner_text().startswith('29.00 × 30.00 mm / 348 × 360 px')
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    tree=ET.parse(d.value.path()).getroot(); ns={'s':'http://www.w3.org/2000/svg'}
    assert tree.get('width')=='70mm' and tree.get('height')=='55mm'
    im=tree.find('s:image',ns); assert im.get('width')=='29' and im.get('height')=='30'
    assert Image.open(BytesIO(base64.b64decode(im.get('href').split(',')[1]))).size==(348,360)
    page.fill('#x','299');assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#status').get_attribute('class')=='error'
    page.fill('#x','0');page.click('#run');assert '27.00 × 30.00' in page.locator('#details').inner_text()
    page.select_option('#corner','1');page.fill('#cx','0');page.locator('#cx').press('Tab');page.click('#run');assert page.locator('#status').get_attribute('class')=='error'
    page.click('#demo');page.click('#run');assert page.locator('#save').is_enabled()
    # local file upload, full solid image gives same center RGB after resampling
    with tempfile.TemporaryDirectory() as t:
        f=Path(t)/'fixture.png';Image.new('RGB',(200,120),(22,99,151)).save(f)
        page.locator('#file').set_input_files(str(f));page.wait_for_function("document.getElementById('photo').width===200")
        page.click('#run'); assert page.evaluate("Array.from(document.querySelector('#preview').getContext('2d').getImageData(0,0,1,1).data)")==[22,99,151,255]
    # invoke print handler without opening the native dialog
    page.evaluate('window.print=()=>{}');page.click('#print');assert page.locator('#paper svg').count()==1
    page.click('#demo');page.fill('#x','126');page.click('#run');page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors, errors
    assert not requests, requests
    print('Browser: sample, invalidation, edge crop, bad corners, upload, SVG download, print handler, 390px overflow PASS; page errors=0 HTTP requests=0')
    browser.close()
