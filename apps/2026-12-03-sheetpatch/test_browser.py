from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((p/'index.html').read_text())
    assert page.locator('#reuse').inner_text()=='4'
    assert page.locator('#ranges').inner_text()=='5–6 / 11'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#move').uncheck(); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#reuse').inner_text()=='3'
    page.locator('#exclude').fill('99');page.locator('#run').click();assert page.locator('#error').inner_text().startswith('再利用不可')
    page.locator('#sample').click();page.locator('#exclude').fill('3');page.locator('#run').click();assert page.locator('#reuse').inner_text()=='3'
    with page.expect_download() as d:page.locator('#download').click()
    assert json.loads(Path(d.value.path()).read_text())['excluded']==[3]
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not [u for u in requests if u.startswith(('http:','https:'))],(errors,requests)
    browser.close()
print('Chromium: sample, move toggle, invalid exclusion, valid exclusion, JSON download, mobile width, no errors or HTTP requests: PASS')
