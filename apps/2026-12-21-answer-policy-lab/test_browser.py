from pathlib import Path
import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['2','5','5','2','0','1']
    page.locator('#Bpunct').uncheck()
    assert page.locator('#export').is_disabled()
    page.locator('#run').click()
    assert page.locator('.metric strong').all_text_contents()==['2','2','2','2','0','0']
    with page.expect_download() as d: page.locator('#export').click()
    assert json.loads(Path(d.value.path()).read_text())['regressions']==2
    page.locator('#fixtures').fill('UNKNOWN\tx')
    page.locator('#run').click()
    assert '辞書にないID' in page.locator('#error').inner_text()
    assert page.locator('#export').is_disabled()
    page.locator('#sample').click()
    assert page.locator('tbody tr').count()==9
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('Browser: initial metrics, policy edit, stale results, JSON download, invalid input, reset, 390px layout, no JS errors or HTTP requests: PASS')
