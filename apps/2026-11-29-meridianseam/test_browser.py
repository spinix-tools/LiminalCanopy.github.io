from pathlib import Path
import json, tempfile, shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '1 → 2' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['geometry']['type']=='MultiLineString'
    with page.expect_download() as d: page.locator('#audit').click()
    assert json.loads(Path(d.value.path()).read_text())['splitBoundaries']==1
    page.locator('#src').fill('{'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert 'エラー' in page.locator('#status').inner_text()
    page.locator('#file').set_input_files({'name':'test.geojson','mimeType':'application/json','buffer':b'{"type":"LineString","coordinates":[[170,0],[-170,10]]}'})
    page.wait_for_function("!document.getElementById('save').disabled")
    assert json.loads(page.locator('#out').input_value())['coordinates'][0][-1]==[180,5]
    page.locator('#src').fill(json.dumps({'type':'Feature','properties':{'name':'<img src=x onerror=alert(1)>'},'geometry':{'type':'LineString','coordinates':[[1,2],[3,4]]}})); page.locator('#run').click(); assert '<img' in page.locator('#out').input_value(); assert page.locator('img').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors; assert not requests,requests
    print('Browser: inline HTML, sample, both downloads, invalidation, invalid JSON, file import, text-only output, 390px, zero JS errors/HTTP requests: PASS')
    browser.close()
