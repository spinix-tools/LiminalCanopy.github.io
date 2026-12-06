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
    assert page.locator('#base').inner_text()=='3人'
    assert page.locator('#peak').inner_text()=='4人'
    assert page.locator('#shortage').inner_text()=='30〜35秒：1人不足'
    assert page.locator('#lanes .track').count()==4
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['peak']==4 and len(data['lanes'])==4
    page.locator('#extra').fill('0'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#peak').inner_text()=='3人' and page.locator('#shortage').inner_text()=='不足なし'
    page.locator('#jobs').fill('A,1,0,1'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click(); assert page.locator('#peak').inner_text()=='4人'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, download, edit invalidation, zero buffer, invalid input, reset, 390px width, no JS errors/requests: PASS')
