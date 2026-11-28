from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; external=[]
    page.set_default_timeout(5000)
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    assert '610 円' in page.locator('#result').inner_text()
    page.screenshot(path=str(Path(__file__).parent/'desktop.png'),full_page=True)
    page.locator('#stock').fill('180'); assert page.locator('#download').is_disabled()
    page.locator('button[type=submit]').click(); assert '0 円' in page.locator('#result').inner_text()
    page.locator('#stock').fill('0');page.locator('#offers').fill('A,10,1,1');page.locator('button[type=submit]').click();assert '170 枚不足' in page.locator('#status').inner_text()
    page.locator('#offers').fill('A,0,1,1');page.locator('button[type=submit]').click();assert page.locator('#download').is_disabled()
    page.locator('#restore').click()
    with page.expect_download() as d:page.locator('#download').click()
    data=json.loads(d.value.path().read_text());assert data['best']['cost']==610
    page.locator('#offers').fill('<img src=x onerror=alert(1)>,100,390,10');page.locator('button[type=submit]').click();assert page.locator('#result img').count()==0
    page.locator('#restore').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(Path(__file__).parent/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('Chromium: sample, invalidation, zero demand, shortage, invalid input, JSON, safe text, mobile, no HTTP or JS errors: PASS')
    browser.close()
