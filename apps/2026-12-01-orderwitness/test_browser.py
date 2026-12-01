from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert '45ペア' in page.locator('#status').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#filter').select_option('merge')
    assert all('新規同順位' in x for x in page.locator('#pairs tr').all_inner_texts())
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert len(report['items'])==10 and sum(report['counts'].values())+report['same']==45
    page.locator('#items').fill('a\nA\n<img src=x onerror=alert(1)>')
    assert page.locator('#save').is_disabled() and page.locator('#results').is_hidden()
    page.locator('#run').click(); assert page.locator('#ranks img').count()==0 and '<img src=x' in page.locator('#ranks').inner_text()
    page.locator('#blocale').fill('zz-ZZ');page.locator('#run').click();assert 'エラー' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click();page.locator('#run').click()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, filter, JSON download, invalidation, literal HTML, unsupported locale, 390px, zero JS errors/network PASS')
