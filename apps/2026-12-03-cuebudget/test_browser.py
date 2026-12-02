from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#out').is_visible()
    print('Sample:',page.locator('#metrics').inner_text())
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#export')
    s=Path(d.value.path()).read_text();assert '昨日の約束を忘れないでね' in s
    with page.expect_download() as d: page.click('#report')
    r=json.loads(Path(d.value.path()).read_text());assert all('text' not in row for row in r['rows']);assert r['before']>=r['after']
    page.fill('#locks','1,2,3');assert not page.locator('#out').is_visible();page.click('#run');assert page.locator('#metrics strong').nth(2).inner_text()=='0ms'
    page.fill('#src','bad');page.click('#run');assert not page.locator('#out').is_visible();assert page.locator('#message').inner_text()
    page.click('#sample');page.fill('#locks','');page.click('#run')
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: HTML content, calculation, SRT and JSON downloads, locked boundaries, invalidation, malformed input, mobile layout, no JS errors or HTTP requests')
