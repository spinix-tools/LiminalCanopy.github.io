import json
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '16 件' in page.locator('#summary').inner_text()
    assert 'N = 6 / 全設問成立可能' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#candidates button').nth(1).click()
    assert 'N = 12' in page.locator('#result').inner_text()
    page.locator('#inspect').fill('5'); assert page.locator('#save').is_disabled()
    page.locator('#detail').click(); assert '成立不能' in page.locator('#result').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['inspected']['n']==5 and len(report['joint'])==16
    page.locator('#data').fill('A, 101');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '0〜100%' in page.locator('#err').inner_text()
    page.locator('#data').fill('<img src=x onerror=alert(1)>, 100');page.locator('#run').click();assert page.locator('#result img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: inline HTML, candidate selection, invalidation, impossible N, JSON, invalid input, escaped HTML, mobile width, zero external requests and errors passed')
