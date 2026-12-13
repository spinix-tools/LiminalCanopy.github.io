from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1180,'height':1100},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['3','1','2/3']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as event: page.click('#save')
    csv=Path(event.value.path()).read_text();assert '1,125,575,350,true,125' in csv and '2,925,1525,1225,false,350' in csv
    page.fill('#holes','');assert page.locator('#output').is_hidden();page.click('#run');assert page.locator('#stats strong').all_text_contents()==['3','3','0/3']
    page.fill('#wall','1000');page.click('#run');assert '配置不能' in page.locator('#status').inner_text();assert page.locator('#output').is_hidden()
    page.click('#reset');page.fill('#frames','450,0');page.click('#run');assert '確認' in page.locator('#status').inner_text()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, CSV, empty hooks, infeasible, invalidation, invalid offset, reset, 390px, no HTTP or page errors: PASS')
    browser.close()
