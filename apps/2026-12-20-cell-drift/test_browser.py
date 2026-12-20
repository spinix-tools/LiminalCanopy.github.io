from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '100 ～ 180 mAh' in page.locator('#results').inner_text()
    assert '未判定' in page.locator('#results').inner_text()
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text()); assert data['groups'][0]['now']==[100,180]
    page.uncheck('#comparable'); assert page.locator('#save').is_disabled()
    page.click('#run'); assert '未判定' in page.locator('table').first.inner_text()
    page.fill('#rows','A|x|100|0\nA|x|100|0');page.click('#run');assert '重複' in page.locator('#message').inner_text();assert page.locator('#save').is_disabled()
    page.click('#reset');assert page.locator('#save').is_enabled()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, missing, download, comparison toggle, stale result, invalid input, reset, 390px, no external HTTP or JS errors')
