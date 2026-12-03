from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['4 組','4 / 6','7 / 7','8']
    assert page.locator('#tasks tr').count()==8
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['plan']['used']==7 and data['plan']['score']==8
    page.locator('#budget').fill('1');assert not page.locator('#result').is_visible();page.locator('#run').click();assert '不足' in page.locator('#message').inner_text()
    page.locator('#sample').click();page.locator('#names').fill('<img src=x onerror=alert(1)>\nB');page.locator('#counts').fill('');page.locator('#weights').fill('');page.locator('#run').click();assert page.locator('#matrix img').count()==0 and '<img' in page.locator('#matrix').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium sample, stale result, insufficient budget, escaped HTML, JSON download, mobile overflow: PASS; JS errors / HTTP requests: 0 / 0')
