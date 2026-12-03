from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load'); method='set_content'
    assert page.locator('.metric').all_text_contents()==['220 / 220 枚','190 / 220 枚']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['sleeved']['packedCards']==190
    page.locator('#slots').fill('大区画 | 70 | 95 | 53\n中区画 | 70 | 95 | 40\n小区画 | 49 | 72 | 35')
    assert page.locator('#save').is_disabled() and page.locator('.metric').count()==0
    page.locator('#run').click(); assert page.locator('.metric').all_text_contents()==['220 / 220 枚','220 / 220 枚']
    page.locator('#decks').fill('invalid'); page.locator('#run').click(); assert page.locator('#status').evaluate("e=>e.classList.contains('bad')") and page.locator('#save').is_disabled()
    page.locator('#decks').fill('<img src=x onerror=alert(1)>|5|10|20|2|11|21|3'); page.locator('#run').click(); assert page.locator('#results img').count()==0
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close(); print(f'Chromium ({method}): sample, JSON, changed capacity, stale result, invalid input, literal HTML, reset, mobile; JS errors 0, HTTP(S) requests 0: PASS')
