from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '500 秒' in page.locator('#stats').inner_text()
    assert page.locator('#issues tr').inner_text().split()==['B','700','1200','500']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#download').click()
    report=json.loads(Path(d.value.path()).read_text()); assert report['unsafeSeconds']==500
    page.locator('#safe').click(); assert '0 秒' in page.locator('#stats').inner_text()
    page.locator('#records').fill('0,A,-1'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#sample').click(); assert '500 秒' in page.locator('#stats').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, safe example, JSON download, stale result, error, reset, 390px, no JS error/HTTP requests: passed')
    b.close()
