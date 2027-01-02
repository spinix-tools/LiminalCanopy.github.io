from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '2 / 5' in page.locator('#stats').inner_text()
    assert page.locator('#scenario option').count()==5
    assert page.locator('#rows tr').count()==4
    page.select_option('#scenario',value='1')
    assert page.locator('#rows .warn').count()==2
    page.click('#subset'); page.wait_for_timeout(250); assert '再生中' in page.locator('#audio').inner_text()
    page.click('#stop'); assert page.locator('#audio').inner_text()==''
    with page.expect_download() as dl: page.click('#export')
    obj=json.loads(Path(dl.value.path()).read_text());assert obj['selected']==1 and obj['result']['safe']==2
    page.fill('#k','2'); assert not page.locator('#results').is_visible();page.click('#run');assert page.locator('#scenario option').count()==10
    page.fill('#score','bad');page.click('#run');assert not page.locator('#results').is_visible();assert '確認' in page.locator('#status').inner_text()
    page.click('#reset');assert '2 / 5' in page.locator('#stats').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: scenario, playback start/stop, JSON, recalculation, invalid input, reset, 390px, no JS errors/HTTP requests: PASS')
