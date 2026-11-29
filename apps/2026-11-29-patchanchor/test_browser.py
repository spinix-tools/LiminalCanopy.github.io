from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':820},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#moves').inner_text()=='1台'
    assert page.locator('#shift').inner_text()=='4ch'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    for button in ['json','csv']:
        with page.expect_download() as info:page.locator('#'+button).click()
        data=Path(info.value.path()).read_text(encoding='utf-8-sig')
        if button=='json':assert json.loads(data)['plan'][1]['newStart']==21
        else:assert 'Wash_B,17,12,21,12,0' in data
    page.locator('#fixtures').fill('a,1,2,4,1\nb,3,2,2,1')
    assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert '配置不能' in page.locator('#status').inner_text()
    page.locator('#fixtures').fill('<img>,1,2,2,0');page.locator('#run').click();assert '不正' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#moves').inner_text()=='1台'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, CSV/JSON downloads, stale result, infeasible, invalid, reset, 390px, JS errors=0, HTTP requests=0 PASS')
