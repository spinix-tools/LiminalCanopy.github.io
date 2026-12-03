from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];http=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:http.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert [page.locator('#'+i).inner_text() for i in ['removed','added','changed']]==['1','0','1']
    assert 'W:pass' in page.locator('#rows').inner_text()
    assert page.locator('#rows tr').count()==2
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#only').uncheck();assert page.locator('#rows tr').count()==6
    with page.expect_download() as d: page.locator('#save').click()
    csv=Path(d.value.path()).read_text();assert '3,B:cc,3,B:cd,change' in csv and '4,W:pass,,,remove' in csv
    page.locator('#b').fill('(;SZ[19];B[aa])');assert not page.locator('#results').is_visible();page.locator('#run').click();assert '盤サイズ' in page.locator('#status').inner_text()
    page.locator('#fb').set_input_files({'name':'sample.sgf','mimeType':'text/plain','buffer':b'(;SZ[9];B[aa])'});page.wait_for_function("document.querySelector('#b').value==='(;SZ[9];B[aa])'");page.locator('#run').click();assert page.locator('#results').is_visible()
    page.locator('#b').fill('(;SZ[9](;B[aa])(;B[bb]))');page.locator('#run').click();assert not page.locator('#results').is_visible()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not http,http;b.close()
print('PASS: Chromium HTML, sample, filter, CSV download/content, size mismatch, SGF file, branch rejection, stale/reset, 390px, 0 JS errors, 0 HTTP(S) requests')
