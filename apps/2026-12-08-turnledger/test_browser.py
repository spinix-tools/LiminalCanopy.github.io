from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#safe').inner_text()=='2/4'
    assert page.locator('#first').inner_text()=='23'
    assert page.locator('#offset').input_value()=='4'
    page.locator('#offset').select_option('0')
    assert page.locator('#first').inner_text()=='19'
    assert page.locator('#peak').inner_text()=='18'
    with page.expect_download() as d: page.locator('#csv').click()
    lines=Path(d.value.path()).read_text().splitlines()
    assert len(lines)==34 and lines[2]=='1,1,F,1,B,-1,F,1'
    page.locator('#pattern').fill('F\nBB')
    assert page.locator('#output').is_hidden()
    page.locator('#run').click();assert '同じ長さ' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#first').inner_text()=='23'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium: ranking, selection, CSV, invalidation, reset, 390px, no JS errors/HTTP requests')
