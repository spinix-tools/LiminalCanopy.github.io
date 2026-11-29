from pathlib import Path
from struct import pack_into
import json
from playwright.sync_api import sync_playwright, expect
P=Path(__file__).resolve().parent

def face(version, flags, offset=0):
    b=bytearray(128)
    for fmt,at,value in [('>I',0,0x10000),('>H',4,1),('>I',12,0x4f532f32),('>I',20,offset+28),('>I',24,100),('>H',28,version),('>H',36,flags)]:
        pack_into(fmt,b,at,value)
    return b

def upload(page,id,b):
    page.locator(id).set_input_files({'name':'fixture.ttf','mimeType':'application/octet-stream','buffer':bytes(b)})

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':950},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((P/'index.html').read_text())
    assert '新たな抵触' in page.locator('#summary').inner_text()
    assert page.locator('tbody tr').count()==6
    page.screenshot(path=str(P/'desktop.png'),full_page=True)
    page.locator('#purpose').select_option('read');page.locator('#subset').select_option('full')
    assert '判定変化なし' in page.locator('#summary').inner_text()
    upload(page,'#file0',face(2,12));expect(page.locator("#fact0")).to_have_text("0x000C")
    assert '最も緩い' in page.locator('#info0').inner_text()
    t=bytearray(20);pack_into('>IIIII',t,0,0x74746366,0x10000,2,20,148);t+=face(4,0,20)+face(4,512,148)
    upload(page,'#file1',t);expect(page.locator("#face1 option")).to_have_count(2)
    page.locator('#face1').select_option('1');assert 'アウトライン禁止' in page.locator('#reasons').inner_text()
    with page.expect_download() as download:page.locator('#save').click()
    data=json.loads(Path(download.value.path()).read_text());assert data['next']['flags']==512 and len(data['rows'])==6 and 'fixture.ttf' not in json.dumps(data)
    upload(page,'#file1',b'bad');expect(page.locator("#summary")).to_contain_text("比較未確定")
    assert page.locator('#save').is_disabled()
    page.locator('#demo').click();assert not page.locator('#save').is_disabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(P/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium inline HTML, sample, file upload, TTC selection, download, malformed input, reset, 390px, 0 page errors, 0 HTTP requests: PASS')
