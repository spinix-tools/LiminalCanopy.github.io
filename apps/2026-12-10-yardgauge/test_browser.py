from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#minimum').inner_text()=='170 mm'
    assert page.locator('#moves').inner_text()=='不成立'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    for _ in range(7):page.locator('#next').click()
    assert page.locator('#progress').inner_text().startswith('手順 7 / 7')
    assert ''.join(page.locator('#tracks .rail').first.locator('.car').all_text_contents())=='DCA'
    page.locator('#prev').click();assert page.locator('#progress').inner_text().startswith('手順 6 / 7')
    page.locator('#lead').fill('170');assert page.locator('#result').is_hidden();page.locator('#run').click()
    assert page.locator('#moves').inner_text()=='7 回'
    with page.expect_download() as d:page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['minimum']==170 and len(data['result']['current']['path'])==7
    page.locator('#goal').fill('ZZ');page.locator('#run').click();assert page.locator('#result').is_hidden()
    page.locator('#sample').click();assert page.locator('#minimum').inner_text()=='170 mm'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: input, invalidation, 7-step playback, undo, JSON, reset, 390px layout, no JS errors or HTTP requests: PASS')
