from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(encoding='utf-8'))
    assert '本番 R1 ／ 予備 R2' in page.locator('#result').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.click('#save')
    assert '予備（未使用）,0,R2,60' in Path(d.value.path()).read_text(encoding='utf-8-sig')
    page.fill('#reeds','60,0,5\n60,0,5');assert page.locator('#save').is_disabled();page.click('#run');assert '本番の予備を確保できません' in page.locator('#result').inner_text()
    page.fill('#sessions','0,0,4');page.click('#run');assert '数値3個' in page.locator('#result').inner_text()
    page.click('#reset');assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium set_content, initial sample, CSV, reserve failure, invalid input, reset, mobile layout, no page errors or HTTP requests: passed')
