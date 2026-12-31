from pathlib import Path
from playwright.sync_api import sync_playwright
import struct
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
 errors=[];requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content(Path(__file__).with_name('index.html').read_text())
 assert page.locator('#before').inner_text()=='4.000'
 assert page.locator('#after').inner_text()=='1.659'
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 with page.expect_download() as dl: page.click('#wavB')
 data=dl.value.path().read_bytes();assert data[:4]==b'RIFF' and len(data)==4140 and struct.unpack_from('<I',data,24)[0]==48000
 with page.expect_download() as dl: page.click('#csv')
 assert len(dl.value.path().read_text().splitlines())==9
 page.click('#listenA');page.wait_for_function("document.querySelector('audio').currentTime > 0")
 page.click('#stop');assert page.locator('audio').evaluate('(a)=>a.paused')
 page.click('#listenB');page.wait_for_function("document.querySelector('audio').currentTime > 0")
 page.fill('#amps','0 0');assert page.locator('#results').is_hidden();page.click('#run');assert page.locator('#results').is_hidden();assert '全ゼロ不可' in page.locator('#status').inner_text()
 page.click('#saw');assert page.locator('#results').is_visible();assert page.locator('#rows tr').count()==16
 page.click('#flat');assert page.locator('#before').inner_text()=='4.000'
 assert not errors and not requests,(errors,requests)
 b.close();print('Chromium UI, WAV/CSV, A/B playback, stop, invalidation, presets, 390px, no HTTP/errors: PASS')
