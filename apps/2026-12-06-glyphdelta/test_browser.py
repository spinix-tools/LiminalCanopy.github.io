from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric b').all_text_contents()==['1','1','0']
    assert page.locator('tr.loss').count()==1
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','changed');assert page.locator('#rows tr').count()==3
    with page.expect_download() as d: page.click('#save')
    text=Path(d.value.path()).read_text();assert 'U+20BB7,1,1,-1,lost' in text
    page.fill('#sample','A𠮷\uFE0F');assert page.locator('#save').is_disabled()
    page.click('#run');assert '選択' in page.locator('#status').inner_text()
    page.set_input_files('#f0','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    page.set_input_files('#f2','/usr/share/fonts/truetype/adf/AccanthisADFStd-Regular.otf')
    page.select_option('#filter','all');page.click('#run');page.wait_for_function("document.getElementById('status').textContent.startsWith('実ファイル')")
    assert page.locator('#rows tr').count()==3
    assert '要確認' in page.locator('#rows').inner_text()
    page.set_input_files('#f2',{'name':'bad.ttf','mimeType':'application/octet-stream','buffer':b'bad'})
    page.click('#run');page.wait_for_function("document.getElementById('status').textContent.includes('フォント')");assert page.locator('#save').is_disabled()
    page.click('#reset');assert page.locator('#rows tr').count()==0
    page.set_viewport_size({'width':390,'height':844});page.click('#demo')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Browser: demo, filters, CSV download, invalidation, missing file, real TTF/OTF, malformed font, reset, mobile, no JS errors or HTTP requests: PASS')
    browser.close()
