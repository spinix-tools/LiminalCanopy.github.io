from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='7'
    assert page.locator('#wrong').inner_text()=='5'
    assert page.locator('#cycles').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    for _ in range(7): page.locator('#next').click()
    assert '完了' in page.locator('#instruction').inner_text() and page.locator('#next').is_disabled()
    assert page.locator('.slot.wrong').count()==0
    page.locator('#prev').click(); assert page.locator('#progress').inner_text().startswith('6 /')
    page.locator('#steps button').first.click(); assert page.locator('#progress').inner_text().startswith('1 /')
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['completedSteps']==1 and len(data['moves'])==7
    page.locator('#tray').uncheck(); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '空き枠' in page.locator('#error').inner_text()
    page.locator('#before').fill('A - B'); page.locator('#target').fill('B A -'); page.locator('#locks').fill('')
    page.locator('#run').click(); assert page.locator('#count').inner_text()=='2'
    page.locator('#example').click(); assert page.locator('#count').inner_text()=='7'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not [r for r in requests if r.startswith(('http:','https:'))],(errors,requests)
    browser.close()
print('PASS: sample, 7 steps, reverse/jump, JSON, invalidation, no-space error, empty-slot plan, reset, 390px, no JS errors/HTTP requests')
