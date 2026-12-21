from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert page.locator('#metrics strong').all_text_contents()==['17','16','4','0/8']
    page.select_option('#choice','0')
    assert '初超過 15' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.click('#export')
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']['first']==15
    page.fill('#draft','F\nBB');assert not page.locator('#result').is_visible()
    page.click('#run');assert page.locator('#error').inner_text()
    page.click('#reset');assert page.locator('#result').is_visible()
    page.fill('#draft','FB');page.fill('#limit','1');page.click('#run')
    assert '初超過 なし' in page.locator('#detail').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not external,(errors,external)
    print('Chromium HTML insertion, sample, selection, download, validation, reset, balanced draft, mobile width, zero JS errors/external HTTP PASS')
    browser.close()
