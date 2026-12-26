from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '衝突 2組（価格相違 1組）' in page.locator('#status').inner_text()
    page.select_option('#filter','collision'); assert page.locator('#results .item').count()==2
    with page.expect_download() as info: page.click('#save')
    assert json.loads(Path(info.value.path()).read_text())['collisionRows']==4
    page.fill('#colors','黒\tBlack\n墨\tInk\n白\tWhite');assert page.locator('#save').is_disabled()
    page.fill('#sizes','S\tSmall\nM\tMedium\nL\tLarge');page.click('#run'); assert '衝突 0組' in page.locator('#status').inner_text()
    page.fill('#stock','invalid');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#sample');assert page.locator('#error').inner_text()==''
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not network,(errors,network)
    print('PASS: Chromium sample, filter, JSON download, map edit, stale-result reset, invalid input, sample reset, 390px; no JS errors or HTTP requests')
    b.close()
