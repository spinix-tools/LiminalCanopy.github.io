from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda req: requests.append(req.url) if req.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#base').inner_text()=='6' and page.locator('#best').inner_text()=='2'
    assert page.locator('#changes').inner_text()=='3'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    lines=Path(d.value.path()).read_text().splitlines()
    assert len(lines)==13 and lines[1]=='1\tE5\t2\t6B\t6B\t-2'
    page.locator('#melody').fill('C5:2 C5:2');assert page.locator('#save').is_disabled() and page.locator('#output').is_hidden()
    page.locator('#run').click();assert page.locator('#best').inner_text()=='2'
    page.locator('#melody').fill('<img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#status').get_attribute('class')=='err' and page.locator('#save').is_disabled()
    page.locator('#melody').fill('D7');page.locator('#run').click();assert page.locator('#save').is_disabled();page.locator('#top').check();page.locator('#run').click();assert page.locator('#tab').inner_text()=='12D#'
    page.locator('#reset').click();assert page.locator('#best').inner_text()=='2'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content, sample, TSV download, invalidation, invalid input, tuning switch, reset, 390px, no JS errors or HTTP requests: PASS')
