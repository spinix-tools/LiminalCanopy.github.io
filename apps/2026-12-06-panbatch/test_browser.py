from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '60 mL' in page.locator('#result').inner_text()
    assert '540 mL' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    saved=json.loads(Path(d.value.path()).read_text());assert saved['best']['margin']==60 and sum(r['amount'] for r in saved['best']['rows'])==980
    page.locator('#total').fill('2000');assert page.locator('#export').is_disabled();page.locator('button[type=submit]').click();assert '全量を分けられません' in page.locator('#result').inner_text() and '1680 mL' in page.locator('#result').inner_text()
    page.locator('#pans').fill('10,2');page.locator('button[type=submit]').click();assert page.locator('#export').is_disabled() and '最小' in page.locator('#result').inner_text()
    page.locator('#reset').click();assert '540 mL' in page.locator('#result').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, JSON download, infeasible, invalid, reset, 390px, 0 page errors / HTTP requests passed')
