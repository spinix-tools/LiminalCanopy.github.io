from pathlib import Path
from playwright.sync_api import sync_playwright
import json,tempfile
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text());assert '0/3' in page.locator('#results').inner_text();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#suggest');assert '0 → 3' in page.locator('#proposal').inner_text();assert page.locator('#apply').is_enabled()
    with page.expect_download() as d:page.click('#download')
    data=json.loads(Path(d.value.path()).read_text());assert data['audit']['estimable']==0 and data['proposal']['best']['estimable']==3
    page.click('#apply');assert '3/3' in page.locator('#results').inner_text()
    with page.expect_download() as d:page.click('#csv')
    assert len(Path(d.value.path()).read_text().splitlines())==97
    page.fill('#grid','invalid');assert page.locator('#download').is_disabled();page.click('#audit');assert '8行' in page.locator('#error').inner_text();page.click('#balanced');assert '3/3' in page.locator('#results').inner_text()
    page.select_option('#mode','edge');assert page.locator('#download').is_disabled();page.click('#audit');assert '3/3' in page.locator('#results').inner_text()
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and not net
    b.close()
print('Chromium inline: examples, proposal/apply, JSON/CSV, validation, stale result, model switch, 390px, zero page errors/HTTP requests passed')
