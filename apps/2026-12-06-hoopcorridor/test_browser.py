from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#count').inner_text()=='3 枠'
    assert page.locator('#baseline').inner_text()=='2 件'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#csv').click()
    assert Path(d.value.path()).read_text().splitlines()==['panel,start_mm,end_mm,width_mm,center_mm','1,0,110,110,55','2,100,210,110,155','3,200,250,50,225']
    page.locator('#zones').fill('0,250'); assert page.locator('#details').is_hidden()
    page.get_by_role('button',name='分割を計算').click(); assert '成立しません' in page.locator('#status').inner_text()
    page.locator('#zones').fill('bad'); page.get_by_role('button',name='分割を計算').click(); assert '形式' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#count').inner_text()=='3 枠'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium, sample, CSV content, invalidation, impossible, malformed, reset, mobile, no errors/network')
