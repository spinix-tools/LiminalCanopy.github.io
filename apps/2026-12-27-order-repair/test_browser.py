from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; net=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '12人' in page.locator('#summary').inner_text()
    assert 'D → A → C → B' in page.locator('#candidates tbody tr').first.inner_text()
    page.get_by_role('button',name='仮追加').first.click()
    assert '13人' in page.locator('#summary').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text())
    assert report['total']==13 and report['complete']==11
    page.locator('#observed').fill('1 | A A')
    assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert '重複' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert '12人' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not net,(errors,net)
    browser.close()
print('PASS: inline HTML, sample, hypothetical append, JSON download, invalid input, reset, 390px, no page errors or HTTP(S) requests')
