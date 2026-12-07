from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['3','9','4','0']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.select_option('#mode','paper'); assert page.locator('#output').is_hidden(); page.click('#run')
    assert page.locator('#metrics strong').all_text_contents()==['2','8','0','1']
    page.select_option('#bind','R'); page.click('#run'); assert page.locator('.spread').first.inner_text()=='1\n16'
    with page.expect_download() as d: page.click('#csv')
    csv=Path(d.value.path()).read_text(); assert '1,1,1,16,15,2' in csv and len(csv.splitlines())==9
    page.fill('#chap','bad');page.click('#run');assert page.locator('#output').is_hidden() and '整数' in page.locator('#status').inner_text()
    page.fill('#chap','8');page.fill('#protect','2 4 6');page.fill('#limit','1');page.fill('#budget','0');page.click('#run');assert '計画なし' in page.locator('#status').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, sample, mode, RTL, CSV, invalid, infeasible, 390px, no JS errors or external requests: PASS')
