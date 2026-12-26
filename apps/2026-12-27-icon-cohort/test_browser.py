from pathlib import Path
from playwright.sync_api import sync_playwright
from io import BytesIO
from PIL import Image,ImageDraw
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('article').count()==3
    assert page.locator('#risk').inner_text()=='3/3'
    recommended=page.locator('#recommend').inner_text()
    page.locator('#apply').click();assert page.locator('#risk').inner_text()=='0/3'
    assert page.locator('#scaleLabel').inner_text()==recommended
    with page.expect_download() as d: page.locator('article button').first.click()
    im=Image.open(d.value.path());assert im.size==(512,512) and im.convert('RGBA').getchannel('A').getextrema()==(255,255)
    with page.expect_download() as d: page.locator('#report').click()
    report=json.loads(Path(d.value.path()).read_text());assert len(report['assets'])==3 and all(a['outsidePixels']==0 for a in report['assets'])
    page.locator('#clear').click();assert page.locator('article').count()==0 and page.locator('#apply').is_disabled()
    def png(opaque=False):
        im=Image.new('RGBA',(64,32),(0,0,0,255 if opaque else 0));ImageDraw.Draw(im).rectangle((5,5,40,20),fill=(255,0,0,255));buf=BytesIO();im.save(buf,format='PNG');return buf.getvalue()
    page.locator('#file').set_input_files([{'name':'test.png','mimeType':'image/png','buffer':png()},{'name':'opaque.png','mimeType':'image/png','buffer':png(True)},{'name':'bad.png','mimeType':'image/png','buffer':b'x'*24}])
    page.wait_for_function("document.querySelector('#status').textContent.includes('bad.png')")
    assert page.locator('article').count()==1 and '透明部分' in page.locator('#status').inner_text() and 'PNGのみ' in page.locator('#status').inner_text()
    page.locator('article button').nth(1).click();assert page.locator('article').count()==0
    page.locator('#sample').click();assert page.locator('article').count()==3
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('PASS inline Chromium, sample, scale',recommended,', PNG download, JSON, valid/invalid files, remove/reset, 390px, zero page errors/HTTP')
    browser.close()
