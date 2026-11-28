from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p = Path(__file__).resolve().parent
with sync_playwright() as w:
    browser = w.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1100,'height':900}, accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#score1').inner_text()=='38 件'
    assert page.locator('#score2').inner_text()=='0 件'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as event: page.click('#save')
    result=json.loads(Path(event.value.path()).read_text())
    assert result['before']==38 and result['risk']==0 and result['changes']==2 and result['tested']==720
    page.check('#l0'); assert page.is_disabled('#save'); page.click('#run'); assert '0 件'==page.locator('#score2').inner_text()
    page.select_option('#s1','○');page.click('#run');assert '重複' in page.locator('#status').inner_text() and page.is_disabled('#save')
    page.fill('#grid','A<B');assert page.is_disabled('#run');page.click('#load');assert '入力' in page.locator('#status').inner_text()
    page.click('#sample');page.emulate_media(media='print');assert not page.locator('#editor').is_visible() and page.locator('#chart2').is_visible();page.emulate_media(media='screen')
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: inline HTML, sample, JSON, lock, duplicate, invalid input, stale result, print CSS, mobile; zero JS errors and HTTP requests.')
