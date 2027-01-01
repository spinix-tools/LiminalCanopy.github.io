from pathlib import Path
from playwright.sync_api import sync_playwright
import wave, csv
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==4
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#passes').fill('1'); assert page.locator('#csv').is_disabled()
    page.locator('#run').click(); assert page.locator('#rows tr').count()==4
    assert page.locator('#rows tr').nth(0).locator('td').nth(1).inner_text()==page.locator('#rows tr').nth(1).locator('td').nth(1).inner_text()
    page.locator('#passes').fill('13');page.locator('#run').click();assert page.locator('#play').is_disabled()
    page.locator('#reset').click();page.locator('#listen').select_option('error');page.locator('#play').click()
    page.wait_for_function("document.querySelector('#status').textContent.includes('Playing')")
    page.locator('#stop').click(); assert page.locator('#status').inner_text()=='停止'
    with page.expect_download() as d:page.locator('#wav').click()
    with wave.open(str(d.value.path())) as w:
        assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(1,2,24000,48000)
        b=w.readframes(48000);assert all(int.from_bytes(b[i:i+2],'little',signed=True)%256==0 for i in range(0,len(b),2))
    with page.expect_download() as d:page.locator('#csv').click()
    with open(d.value.path()) as f: rows=list(csv.DictReader(f));assert len(rows)==24 and len({r['route'] for r in rows})==4
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: UI, invalidation, playback, WAV, CSV, mobile layout, no HTTP or JS errors passed')
