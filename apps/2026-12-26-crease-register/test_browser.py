from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '安全: 11/21 点' in page.locator('#result').inner_text()
    assert '全候補が安全' in page.locator('#result').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    with page.expect_download() as download:
        page.locator('#save').click()
    data=json.loads(Path(download.value.path()).read_text());assert data['results'][0]['count']==11
    page.locator('#folds').fill('97,97,100');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '指示マーク不一致' in page.locator('#result').inner_text()
    page.locator('#width').fill('0');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click();assert '安全: 11/21 点' in page.locator('#result').inner_text()
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, download, invalidation, conflict, invalid input, reset, 390px and no network/errors passed (set_content)')
