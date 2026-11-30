from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert '最小性確認済み' in page.locator('#proof').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text())
    assert r['optimal'] and len(r['selected'])==7 and not any(c['missing'] for c in r['coverage'])
    page.locator('#locales').fill('ar'); assert not page.locator('#result').is_visible()
    page.locator('#limit').fill('0');page.locator('#extra').fill('');page.locator('#run').click()
    assert '5' in page.locator('#metrics').inner_text()
    page.locator('#locales').fill('xx-YY');page.locator('#run').click();assert not page.locator('#result').is_visible()
    page.locator('#reset').click(); assert page.locator('#result').is_visible()
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests
    browser.close()
print('PASS: Chromium inline HTML, download, invalidation, missing categories, invalid locale, reset, mobile, zero page errors and HTTP requests')
