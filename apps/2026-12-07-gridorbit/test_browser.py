from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '成立します' in page.locator('#message').inner_text()
    assert page.locator('#before .cell').count()==49
    assert page.locator('#after .changed').count()==2
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['minimumEdits']==2
    page.locator('#next').click();assert '2 / 3' in page.locator('#ordinal').inner_text()
    page.locator('#prev').click();assert '1 / 3' in page.locator('#ordinal').inner_text()
    page.locator('#apply').click();assert '最少 0' in page.locator('#message').inner_text()
    page.locator('#bad').click();assert '矛盾' in page.locator('#message').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#grid').fill('bad');page.locator('#run').click();assert '矩形' in page.locator('#message').inner_text()
    page.locator('#sample').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, changes, JSON, apply, conflict, invalid input, 390px, no errors/network PASS')
    browser.close()
