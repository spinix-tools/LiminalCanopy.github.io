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
    assert page.locator('#groups tr').count()==3
    assert '組合せのみ差' in page.locator('#groups tr').first.inner_text()
    page.locator('#groups button').first.click()
    assert 'Aのみの出現 3件' in page.locator('#detail').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','relation'); assert page.locator('#groups tr').count()==1
    with page.expect_download() as dl: page.click('#download')
    report=json.loads(Path(dl.value.path()).read_text()); assert [g['status'] for g in report['groups']]==['relation','count','value']
    page.select_option("#filter","all")
    page.fill('#a','g,a,b\nX,01,red'); assert page.locator('#download').is_disabled()
    page.fill('#b','b,g,a\nred,X,01'); page.click('#prepare');page.click('#run'); assert '一致' in page.locator('#groups').inner_text()
    page.fill('#b','b,g,a\nred,X');page.click('#prepare');assert '列数' in page.locator('#error').inner_text();assert page.locator('#run').is_disabled()
    page.select_option('#encoding','shift_jis')
    page.locator('#fa').set_input_files({'name':'a.csv','mimeType':'text/csv','buffer':'g,a,b\n甲,001,赤'.encode('cp932')})
    page.locator('#fb').set_input_files({'name':'b.csv','mimeType':'text/csv','buffer':'g,a,b\n甲,001,青'.encode('cp932')})
    page.wait_for_function("document.getElementById('a').value.includes('赤') && document.getElementById('b').value.includes('青')")
    page.click('#prepare');page.click('#run');assert '単列にも差' in page.locator('#groups').inner_text()
    page.fill('#a','g,a\n<img src=x onerror=alert(1)>,x');page.fill('#b','g,a\n<img src=x onerror=alert(1)>,y');page.click('#prepare');page.click('#run');assert page.locator('#groups img').count()==0
    page.click('#sample');page.select_option('#filter','all');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not requests,requests
    browser.close()
print('PASS: sample, detail, filter, JSON download, invalidation, malformed CSV, CP932 file input, inert HTML, mobile, no JS exceptions or HTTP requests')
