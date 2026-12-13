from pathlib import Path
from playwright.sync_api import sync_playwright
import json, struct
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#status').inner_text()=='1候補'
    assert '+12 samples' in page.locator('#candidates').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    for kind, expected in [('change','共通候補なし'),('periodic','複数候補'),('silent','証拠不足')]:
        page.select_option('#demo',kind);assert page.locator('#status').inner_text()==expected
    page.click('#reset');page.fill('#lag','129');assert page.locator('#result').is_hidden();page.click('#run');assert '範囲外' in page.locator('#error').inner_text()
    page.click('#reset')
    with page.expect_download() as d: page.click('#save')
    assert json.loads(Path(d.value.path()).read_text())['common']==[{'d':12,'p':1}]
    # Local WAV ingestion: deterministic synthetic stereo fixture, right delayed by 5 samples.
    import random
    rng=random.Random(12);L=[rng.randint(-20000,20000) for _ in range(5000)];R=[0]*5+L[:-5]
    raw=b''.join(struct.pack('<hh',x,y) for x,y in zip(L,R)); wav=b'RIFF'+struct.pack('<I',36+len(raw))+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,2,8000,32000,4,16)+b'data'+struct.pack('<I',len(raw))+raw
    page.locator('#file').set_input_files({'name':'fixture.wav','mimeType':'audio/wav','buffer':wav});page.click('#run');page.wait_for_function("document.querySelector('#candidates').textContent.includes('+5 samples')")
    page.locator('#file').set_input_files({'name':'bad.wav','mimeType':'audio/wav','buffer':b'bad'});page.click('#run');page.wait_for_function("document.querySelector('#error').textContent.length>0");assert page.locator('#result').is_hidden()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests);b.close()
print('Chromium: 4 demos, edit invalidation, invalid input, JSON download, valid/invalid local WAV, reset, 390px, 0 JS errors/HTTP requests passed')
