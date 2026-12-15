from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(),wait_until='load')
    assert '15 / 75 / 137 / 195' in page.locator('#status').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    assert '137,3,new,137' in Path(d.value.path()).read_text()
    page.fill('#gap','70');assert page.locator('#save').is_disabled();page.click('#run');assert 'ありません' in page.locator('#status').inner_text()
    page.fill('#holes','bad');page.click('#run');assert '整数' in page.locator('#status').inner_text()
    page.click('#reset');assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium UI, CSV, infeasible and invalid inputs, reset, 390px, no page errors or external HTTP requests')
