from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#isolated').inner_text()=='8'
    assert page.locator('#critical').inner_text()=='8'
    assert page.locator('#worst').inner_text()=='14'
    page.locator('#grid button').nth(13).click()
    assert '新規脱落 14' in page.locator('#simulation').inner_text()
    page.locator('#clear').click(); page.locator('#baseline').click()
    page.locator('#mode').select_option('anchor'); page.locator('#grid button').nth(44).click()
    assert '最大脱落 14 →' in page.locator('#compare').inner_text()
    assert int(page.locator('#worst').inner_text())<14
    with page.expect_download() as info: page.locator('#download').click()
    result=json.loads(info.value.path().read_text()); assert result['baseline']['worst']==14 and result['audit']['worst']<14
    page.locator('#pattern').fill('bad'); assert page.locator('#download').is_disabled(); page.locator('#apply').click(); assert '長方形' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, break, compare, anchor edit, download JSON, invalidation, invalid input, reset, 390px, no JS errors or HTTP requests: PASS')
