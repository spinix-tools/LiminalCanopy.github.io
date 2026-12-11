from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#matrix tr').count()==25
    assert page.locator('#stats').inner_text().count('0 / 25')==1
    assert '2 / 25' in page.locator('#stats').inner_text()
    assert page.locator('#shift').input_value()=='1'
    assert '全音が収まります' in page.locator('#detailSummary').inner_text()
    page.select_option('#mode','strict'); assert '音域外 1 音' in page.locator('#detailSummary').inner_text()
    page.select_option('#mode','flex'); page.select_option('#shift','2')
    with page.expect_download() as d:page.click('#save')
    report=json.loads(Path(d.value.path()).read_text());assert report['selected']=={'mode':'flex','shift':2};assert report['analysis']['flex'][14]['bad']==0
    page.locator('#parts').fill('bad');assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#error').inner_text()
    page.click('#reset');assert page.locator('#error').inner_text()==''
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: HTML direct load, 25 candidates, mode switch, JSON, invalidation/reset, mobile width, no JS errors or HTTP requests')
