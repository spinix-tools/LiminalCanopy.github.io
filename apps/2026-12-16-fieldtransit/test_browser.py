from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '0.9944° 〜 1.0027°' in page.locator('#result').inner_text()
    assert '比較値は共通範囲外' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#data').fill('0,100,1,full\n0,200,1,bound')
    assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert '共通範囲なし' in page.locator('#result').inner_text()
    page.locator('#data').fill('0,100,1,bound');page.locator('#run').click();assert '以上' in page.locator('#result').inner_text()
    with page.expect_download() as info: page.locator('#export').click()
    assert json.loads(Path(info.value.path()).read_text())['hi'] is None
    page.locator('#data').fill('bad');page.locator('#run').click();assert page.locator('#export').is_disabled()
    page.locator('#sample').click();page.locator('#err').fill('0');page.locator('#start').click();page.wait_for_timeout(200);page.locator('#stop').click();page.locator('#add').click();assert len(page.locator('#data').input_value().splitlines())==5
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: sample, conflict, lower-only, JSON download, invalidation, invalid input, stopwatch, add, reset, 390px, 0 JS errors, 0 HTTP requests')
