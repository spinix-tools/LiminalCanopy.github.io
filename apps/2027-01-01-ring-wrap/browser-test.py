from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile,wave,struct
base=Path(__file__).parent
with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    print(page.locator('#stats').inner_text())
    assert '16000 frames' in page.locator('#stats').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('#wet'); page.wait_for_function('node!==undefined && node!==null'); page.click('#stop'); assert page.evaluate('node===null')
    page.click('#dry'); page.wait_for_function('node!==undefined && node!==null'); page.click('#stop')
    with page.expect_download() as d: page.click('#save')
    dest=Path(tmp)/'result.wav';d.value.save_as(dest)
    with wave.open(str(dest)) as w: assert (w.getnframes(),w.getframerate(),w.getnchannels())==(16000,16000,1)
    page.fill('#seconds','0');assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#error').inner_text()
    f=Path(tmp)/'stereo.wav'
    with wave.open(str(f),'wb') as w:
        w.setparams((2,2,8000,0,'NONE','not compressed')); w.writeframes(struct.pack('<hh',1000,-1000)*16000)
    page.locator('#file').set_input_files(str(f));page.wait_for_function("document.getElementById('source').textContent.includes('8000 Hz')")
    assert '8000 frames' in page.locator('#stats').inner_text()
    with page.expect_download() as d:page.click('#save')
    d.value.save_as(dest)
    with wave.open(str(dest)) as w:
        assert (w.getnframes(),w.getnchannels())==(8000,2)
        assert struct.unpack('<hh',w.readframes(1))==(2000,-2000)
    page.click('#demo');assert '16000 frames' in page.locator('#stats').inner_text()
    assert not errors,errors;assert not requests,requests
    browser.close()
print('Chromium UI, start/stop, stereo import/export, validation, 390px, no network or page errors passed')
