from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#issues tr').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#separate'); assert page.locator('#issues tr').count()==0
    page.click('#shared'); assert page.locator('#issues tr').count()==3
    page.get_by_label('Track 2 ch',exact=True).select_option('2'); assert page.locator('#issues tr').count()==1
    page.locator('#filter').select_option('cross'); assert page.locator('#issues tr').count()==0
    with page.expect_download() as d: page.click('#save')
    report=json.loads(Path(d.value.path()).read_text()); assert report['counts']=={'cross':0,'local':0,'boundary':1}
    data=page.evaluate('Array.from(demo())')
    page.locator('#file').set_input_files({'name':'test.mid','mimeType':'audio/midi','buffer':bytes(data)})
    page.wait_for_function("document.querySelector('#status').textContent.includes('読み込み完了')")
    assert page.locator('#issues tr').count()==2
    page.locator('#file').set_input_files({'name':'bad.mid','mimeType':'audio/midi','buffer':b'bad'})
    page.wait_for_function("document.querySelector('#status').className === 'error'")
    assert page.locator('#save').is_disabled()
    page.click('#sample');page.locator('#filter').select_option('all');assert page.locator('#issues tr').count()==3
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not external,external
    b.close()
print('PASS: HTML content, routing, channel override, filter, JSON download, valid/invalid upload, mobile width, 0 errors / external requests')
