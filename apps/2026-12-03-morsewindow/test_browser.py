from pathlib import Path
import json, wave
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    page=b.new_page(viewport={'width':1050,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert '20.000' in page.locator('#metrics').inner_text()
    page.wait_for_function("document.querySelector('audio').readyState >= 1")
    assert abs(page.locator('audio').evaluate('(a)=>a.duration')-20)<.01
    with page.expect_download() as d: page.click('#wav')
    with wave.open(str(d.value.path()),'rb') as w: assert (w.getframerate(),w.getnframes(),w.getnchannels())==(16000,320000,1)
    with page.expect_download() as d: page.click('#json')
    assert abs(json.loads(Path(d.value.path()).read_text())['total']-20)<1e-7
    page.fill('#duration','1'); assert not page.locator('#result').is_visible(); page.click('#run'); assert '最短' in page.locator('#status').inner_text()
    page.click('#reset'); assert page.locator('#result').is_visible()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors, errors; assert not requests, requests
    print('Chromium: generation, audio metadata, WAV/JSON downloads, invalidation, impossible target, reset, 390px viewport passed; JS exceptions / HTTP requests: 0 / 0')
    b.close()
