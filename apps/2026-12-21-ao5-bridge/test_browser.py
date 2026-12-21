from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent/'index.html'
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content(p.read_text())
    assert page.locator('#result').is_visible()
    assert page.locator('#metrics strong').all_text_contents()==['14.98 秒','14.48 秒','14.99','15.16']
    assert '連続達成 不可' in page.locator('#status').inner_text()
    page.locator('#x').fill('14.48');assert page.locator('#save').is_disabled();assert not page.locator('#result').is_visible()
    page.locator('#run').click();assert '連続達成 可' in page.locator('#status').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    v=json.loads(d.value.path().read_text());assert v['x']==1448 and v['passA'] and v['passB']
    page.locator('#x').fill('DNF');page.locator('#run').click();assert '連続達成 不可' in page.locator('#status').inner_text()
    page.locator('#x').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert page.locator('#result').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML insertion, sample, edits, result invalidation, download, DNF, invalid input, reset, 390px, no HTTP requests or JS errors')
