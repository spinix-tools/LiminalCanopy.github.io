from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.problem').count()==6 and '591,822' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.get_by_label('Q1 解答').fill('5');page.get_by_role('button',name='採点').first.click();assert '正解' in page.locator('.problem').first.inner_text()
    page.locator('#reveal').click();assert page.locator('details[open]').count()==6
    with page.expect_download() as d: page.locator('#save').click()
    r=json.loads(Path(d.value.path()).read_text());assert r['total']==591822 and r['problems'][0]['answer']==5
    page.locator('#next').click();assert page.locator('#offset').input_value()=='43';assert page.locator('.problem').count()==6
    page.locator('#start').fill('99');page.locator('#mode').select_option('plus');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '存在しません' in page.locator('#result').inner_text()
    page.locator('#q0').fill('99');page.locator('#run').click();assert '整数' in page.locator('#message').inner_text()
    page.locator('#start').fill('23');page.locator('#mode').select_option('mixed');page.locator('#q0').fill('2');page.locator('#run').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests);browser.close()
print('PASS: generate, answer check, reveal, JSON download, next set, impossible/invalid, stale-result prevention, 390px viewport; 0 JS errors/HTTP requests')
