from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#bestEnd').inner_text()=='7.08 秒'
    assert page.locator('#fixedEnd').inner_text()=='10.00 秒'
    assert page.locator('#schedule tr').count()==7
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.select_option('#objective','peak');assert page.locator('#result').is_hidden()
    page.click('#run');assert page.locator('#result').is_visible()
    with page.expect_download() as d:page.click('#save')
    result=json.loads(Path(d.value.path()).read_text());assert result['input']['objective']=='peak' and result['count']==16384 and len(result['best']['rows'])==7
    page.fill('#hours','24');page.click('#run');assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
    page.click('#reset');assert page.locator('#bestEnd').inner_text()=='7.08 秒'
    page.fill('#positions','A,-10,-8\nB,-5,-4\nC,-2,0\nD,0,2\nE,3,4\nF,8,10');page.click('#run');assert '279,936' in page.locator('#status').inner_text()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: inline HTML Chromium, sample, objective, stale output, JSON, invalid input, reset, maximum, mobile 390px, no exceptions/network.')
