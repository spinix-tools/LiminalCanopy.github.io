from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#after').inner_text()=='54/54'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#budget').fill('0');assert page.locator('#result').is_hidden();page.locator('#run').click();assert page.locator('#after').inner_text()=='12/54'
    page.locator('#budget').fill('101');page.locator('#run').click();assert page.locator('#result').is_hidden();assert '予算' in page.locator('#status').inner_text()
    page.locator('#reset').click()
    with page.expect_download() as dl:page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['result']['after']==54 and len(data['result']['added'])==8
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: direct HTML load, initial plan, budget change, invalid input, reset, JSON download, mobile width, zero JS errors and HTTP requests')
