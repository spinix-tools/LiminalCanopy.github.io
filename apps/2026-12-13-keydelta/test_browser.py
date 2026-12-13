from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#metrics strong').all_inner_texts()==['2','6','2','1','2','6 → 8']
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    t=json.loads(Path(dl.value.path()).read_text())['totals'];assert t['oldPairs']==2 and t['newPairs']==6
    page.locator('#width').uncheck();assert page.locator('#save').is_disabled() and page.locator('#result').is_hidden()
    page.locator('#run').click();assert page.locator('#metrics strong').nth(1).inner_text()=='4'
    page.locator('#left').fill('a,b\n1');page.locator('#run').click();assert '入力エラー' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests;browser.close()
print('PASS: browser sample, JSON download, normalization toggle, invalidation, invalid CSV, reset, 390px, zero JS errors/HTTP requests')
