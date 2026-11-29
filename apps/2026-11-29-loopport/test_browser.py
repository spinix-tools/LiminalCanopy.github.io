from pathlib import Path
import json, struct
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4800 – 14399' in page.locator('#report').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    wav=Path(d.value.path()).read_bytes(); assert wav[:4]==b'RIFF' and struct.unpack_from('<II',wav,len(wav)-16)==(4800,14399)
    with page.expect_download() as d: page.locator('#json').click()
    assert json.loads(Path(d.value.path()).read_text())['end']==14399
    page.locator('#offset').fill('-5000');assert page.locator('#save').is_disabled()
    page.locator('#offset').fill('10');assert '4810 – 14409' in page.locator('#report').inner_text()
    page.locator('#source').set_input_files({'name':'bad.wav','mimeType':'audio/wav','buffer':b'not wav'})
    page.wait_for_function("document.getElementById('status').textContent.includes('不正')")
    assert page.locator('#json').is_disabled()
    a=bytes(page.evaluate('Array.from(sample(44100,22050,[4410,13229]))'))
    t=bytes(page.evaluate('Array.from(sample(48000,24000,null))'))
    page.locator('#source').set_input_files({'name':'a.wav','mimeType':'audio/wav','buffer':a})
    page.locator('#target').set_input_files({'name':'b.wav','mimeType':'audio/wav','buffer':t})
    page.wait_for_function("!document.getElementById('save').disabled")
    assert '4810 – 14409' in page.locator('#report').inner_text()
    page.locator('#demo').click();assert '4800 – 14399' in page.locator('#report').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests
    b.close()
print('Chromium: inline HTML, sample, WAV/JSON download, offset, invalid WAV, file import, reset, mobile width, no JS errors/HTTP requests: PASS')
