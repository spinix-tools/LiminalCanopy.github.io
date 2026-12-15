from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#back button').count()==30
    page.locator('#back button').first.click()
    assert page.locator('#back button').first.get_attribute('aria-pressed')=='true'
    page.locator('#check').click(); assert page.locator('#scores .score').count()==4
    page.locator('#reveal').click(); assert '正解！' in page.locator('#summary').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['distance']==0 and data['answer']==data['expected']
    page.locator('#back button').first.click(); assert page.locator('#save').is_disabled()
    page.locator('#target').fill('11');page.locator('#load').click();assert '前のお題' in page.locator('#error').inner_text()
    page.locator('#target').fill('0');page.locator('#load').click();page.locator('#check').click();assert '同点' in page.locator('#summary').inner_text()
    page.locator('#target').fill('1 12 145 0 245');page.locator('#load').click();page.locator('#reveal').click()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});page.locator('#target').fill('1 '*12);page.locator('#load').click();page.locator('#reveal').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: interactions, JSON download, invalid input, ties, stale result, 390px layout PASS; JS errors=0; HTTP requests=0')
