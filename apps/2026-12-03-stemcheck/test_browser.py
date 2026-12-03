from pathlib import Path
from playwright.sync_api import sync_playwright
import json, io, wave, struct
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((p/'index.html').read_text())
    assert page.locator('#sync').inner_text()=='2/3' and page.locator('#warn').inner_text()=='1'
    assert '-12.500 ms' in page.locator('#tracks').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#mode').select_option('full');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert page.locator('#sync').inner_text()=='3/3'
    def wav(n):
        f=io.BytesIO()
        with wave.open(f,'wb') as a:
            a.setnchannels(1);a.setsampwidth(2);a.setframerate(8000);a.writeframes(struct.pack('<'+'h'*n,*([0]*n)))
        return f.getvalue()
    page.locator('#files').set_input_files([{'name':'a.wav','mimeType':'audio/wav','buffer':wav(80)},{'name':'b.wav','mimeType':'audio/wav','buffer':wav(81)},{'name':'<bad>.wav','mimeType':'audio/wav','buffer':b'bad'}])
    page.wait_for_function("document.getElementById('sync').textContent==='1/3'")
    assert page.locator('#err').inner_text()=='1'
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert len(data['rows'])==3 and data['rows'][1]['length']==81 and data['rows'][2]['error']
    page.locator('#demo').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not [u for u in requests if u.startswith(('http:','https:'))],(errors,requests)
    b.close()
print('PASS: Chromium demo, mode change, actual WAV import, malformed file, JSON download, mobile width, 0 JS errors/HTTP requests.')
