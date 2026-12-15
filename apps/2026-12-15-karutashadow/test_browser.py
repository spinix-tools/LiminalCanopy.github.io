from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#risks').inner_text()=='7'
    page.locator('#cards button').first.click()
    assert '#67' in page.locator('#detail').inner_text()
    page.select_option('#draw','67');page.click('#read')
    assert '短縮' in page.locator('#change').inner_text()
    assert 'はるす→はる' in page.locator('#history').inner_text()
    page.click('#undo');assert page.locator('#unread').inner_text()=='100'
    page.click('#only');assert page.locator('#cards button').count()==7
    page.click('#quiz');assert not page.locator('#cards').is_visible()
    answer=page.evaluate('question.full');page.fill('#answer',answer);page.click('#check');assert page.locator('#feedback').inner_text()=='正解！'
    with page.expect_download() as dl:page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text());assert len(data['rows'])==8 and not data['read']
    page.fill('#field','2 2');page.click('#start');assert page.locator('#error').inner_text()
    page.click('#random');assert page.locator('#remaining').inner_text()=='50'
    page.click('#sample');page.locator('#only').uncheck();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: initial, blockers, read/undo, filter, quiz, JSON, invalid input, random/reset, 390px, 0 errors/HTTP')
