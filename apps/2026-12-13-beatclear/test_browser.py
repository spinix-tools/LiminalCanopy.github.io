from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '0.000 m' in page.locator('#result').inner_text()
    page.click('#best'); assert '2.121 m' in page.locator('#result').inner_text();assert '0組' in page.locator('#result').inner_text()
    page.click('#closest'); assert page.locator('#clock').inner_text()=='3.00 s'
    with page.expect_download() as d:page.click('#export')
    obj=json.loads(Path(d.value.path()).read_text());assert obj['selected']['delay']==2 and len(obj['candidates'])==9
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.fill('#rows','broken');assert page.locator('#controls').is_hidden();page.click('#run');assert page.locator('#error').inner_text()
    page.click('#reset');assert '0.000 m' in page.locator('#result').inner_text()
    page.click('#play');page.wait_for_timeout(250);page.click('#play');assert float(page.locator('#time').input_value())>0
    assert not errors and not requests,(errors,requests)
    print('PASS: Chromium input, optimal selection, closest time, JSON download, mobile width, invalidation, reset, playback; 0 page errors / HTTP requests.')
    browser.close()
