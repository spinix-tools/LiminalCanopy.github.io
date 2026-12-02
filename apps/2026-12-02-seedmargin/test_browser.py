from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#recommend').inner_text()=='77 粒'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.fill('#tested','100');page.fill('#sprouted','80');assert page.locator('#output').is_hidden()
    page.click('button[type=submit]');assert page.locator('#recommend').inner_text()=='59 粒'
    with page.expect_download() as d: page.click('#save')
    assert json.loads(Path(d.value.path()).read_text())['recommended']==59
    page.fill('#cells','40');page.click('button[type=submit]');assert page.locator('#recommend').inner_text()=='未達'
    page.fill('#sprouted','101');page.click('button[type=submit]');assert '以下' in page.locator('#error').inner_text() and page.locator('#output').is_hidden()
    page.click('#reset');assert page.locator('#recommend').inner_text()=='77 粒'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
    print('PASS Chromium set_content, recalculation, invalidation, invalid input, unreachable, JSON download, reset, 390px, no page errors / HTTP(S) requests')
