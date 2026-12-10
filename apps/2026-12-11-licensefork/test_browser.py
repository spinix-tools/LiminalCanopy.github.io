from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats .stat strong').all_text_contents()==['5','2','2','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','loss');assert page.locator('#rows tr').count()==2
    page.locator('#details summary').first.click();assert page.locator('#details details[open]').count()==1
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert len(data['rows'])==5 and data['rows'][1]['lost']==[['Apache-2.0','MIT']]
    page.fill('#parts','bad');assert page.locator('#save').is_disabled();assert page.locator('#output').is_hidden()
    page.click('#run');assert 'タブ区切り' in page.locator('#error').inner_text()
    page.click('#sample');assert page.locator('#rows tr').count()==5
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: HTML set_content, sample, filter, details, JSON download, invalidation, validation, reset, 390px, no page errors/HTTP requests')
