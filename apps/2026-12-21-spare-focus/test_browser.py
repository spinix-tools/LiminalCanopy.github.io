import shutil
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.item').count()==6
    assert '配分 20 / 20' in page.locator('.summary').inner_text()
    page.locator('#budget').fill('3');assert page.locator('.item').count()==0
    page.locator('#run').click();assert '配分 3 / 3' in page.locator('.summary').inner_text()
    with page.expect_download() as event:page.get_by_text('JSONを保存',exact=True).click()
    d=json.loads(Path(event.value.path()).read_text());assert d['used']==3
    page.locator('#data').fill('1,1,2,0');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('.item').count()==0
    page.locator('#sample').click();page.locator('#mode').select_option('freq');page.locator('#run').click();assert page.locator('.item').count()==6
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('PASS: Chromium sample, edit/invalidate, JSON download, validation, mode switch, 390px, no errors or HTTP requests')
    browser.close()
