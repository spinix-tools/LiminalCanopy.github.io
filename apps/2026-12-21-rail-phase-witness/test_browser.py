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
    assert '矛盾あり' in page.locator('#status').inner_text()
    assert page.locator('#candidates').inner_text().count('行')==3
    page.click('#two')
    assert '1接続の無効化では' in page.locator('#candidates').inner_text()
    page.fill('#edges','A B S\nB C R\nC A R')
    assert page.is_disabled('#save') and '未検査' in page.locator('#status').inner_text()
    page.click('#run')
    assert '矛盾なし' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['conflicts']==0 and len(data['edges'])==3
    page.fill('#edges','A B !');page.click('#run');assert '行1' in page.locator('#status').inner_text() and page.is_disabled('#save')
    page.click('#demo');assert '矛盾あり' in page.locator('#status').inner_text()
    page.click('#clear');assert page.input_value('#edges')=='' and page.is_disabled('#save')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML insertion, sample, dual conflicts, stale results, consistent graph, JSON download, invalid input, reset, 390px, zero JS errors/HTTP requests')
