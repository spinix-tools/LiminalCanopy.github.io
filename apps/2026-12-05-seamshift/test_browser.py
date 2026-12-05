from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#pages').inner_text()=='8'
    assert page.locator('#penalty').inner_text()=='0'
    assert page.locator('#base').inner_text()=='8'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#budget').fill('6')
    assert page.locator('#export').is_disabled()
    page.locator('#run').click()
    assert page.locator('#pages').inner_text()=='6'
    assert page.locator('#penalty').inner_text()=='8'
    with page.expect_download() as d: page.locator('#export').click()
    lines=Path(d.value.path()).read_text().splitlines()
    assert len(lines)==7 and lines[0]=='id,x_mm,y_mm,width_mm,height_mm'
    page.locator('#budget').fill('1');page.locator('#run').click()
    assert '最低 6' in page.locator('#error').inner_text() and page.locator('#export').is_disabled()
    page.locator('#reset').click();assert page.locator('#pages').inner_text()=='8'
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium HTML, sample, budget, stale result, CSV, invalid budget, reset, 390px, no JS errors or HTTP requests: PASS')
