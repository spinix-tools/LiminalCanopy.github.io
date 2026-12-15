from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert page.locator('#stats .stat b').all_text_contents()==['4','30–32','2','31']
    page.check('#exact'); assert page.locator('#counts tr').nth(1).locator('td').all_text_contents()[:4]==['12音の後','1','1','0']
    page.locator('#choices select').nth(1).select_option('1');page.locator('#choices select').nth(2).select_option('1')
    assert '総音数 31' in page.locator('#selected').inner_text() and '行内境界 1' in page.locator('#selected').inner_text()
    with page.expect_download() as d:page.click('#download')
    data=json.loads(d.value.path().read_text());assert data['selected']['status']==['aligned','inside','aligned','aligned']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.fill('#source','漢字');assert not page.locator('#result').is_visible();page.click('#go');assert page.locator('#err').inner_text()
    page.fill('#source','あ');page.select_option('#form','5,7,5');page.click('#go');assert page.locator('#counts tr').first.locator('td').all_text_contents()[1:4]==['—','—','—']
    page.uncheck('#exact');assert page.locator('#counts tr').first.locator('td').all_text_contents()[1:4]==['0','0','1']
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium rendering, exact filter, alternate selections, JSON download, invalidation, invalid/zero-match input, reset, 390px overflow, 0 JS errors / HTTP requests')
