from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#summary').inner_text()=='3 / 4 人の単独欠席に対応'
    assert page.locator('.case.fail').count()==1
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['result']['cases'])==4
    page.locator('#bells').fill(page.locator('#bells').input_value().replace('A5,D,D','A5,D,D A B C'))
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('#summary').inner_text()=='4 / 4 人の単独欠席に対応'
    page.locator('#events').fill('unknown')
    page.locator('#run').click()
    assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: default, JSON download, input invalidation, full coverage after edit, invalid input, reset, 390px layout, 0 JS errors / external HTTP requests')
