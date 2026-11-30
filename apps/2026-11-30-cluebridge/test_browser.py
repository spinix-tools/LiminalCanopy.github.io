from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['2','5','4','4']
    assert page.locator('#newBoard button').count()==25
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    report=json.loads(dl.value.path().read_text())['report']
    assert report['transfer']==[{'from':'2D','to':'1D','text':'第2タテのカギ（例）'}]
    page.select_option('#filter','review'); assert page.locator('#rows tr').count()==8
    page.locator('#same').click(); assert page.locator('#stats b').all_text_contents()==['11','0','0','0']
    page.locator('#newBoard button').first.click(); assert '変更マス 1' in page.locator('#message').inner_text()
    page.fill('#next','invalid'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '盤面は' in page.locator('#message').inner_text()
    page.locator('#sample').click(); page.fill('#clues','2D\t<img src=x onerror=alert(1)>'); page.locator('#run').click(); assert page.locator('#rows img').count()==0; assert '<img' in page.locator('#rows').inner_text()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Browser: sample, JSON, filter, copy, click, invalidation, invalid input, HTML escaping, mobile; no JS errors or HTTP requests')
    browser.close()
