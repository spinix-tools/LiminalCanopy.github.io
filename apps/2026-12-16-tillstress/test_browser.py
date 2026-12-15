from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text(),wait_until='load')
    assert '追加準備額400' in page.locator('#metrics').inner_text().replace('\n','')
    assert '不足する順序あり' in page.locator('#verdict').inner_text()
    assert '行2' in page.locator('#witness').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#apply').click(); assert '全順序: 成立' in page.locator('#verdict').inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    report=json.loads(Path(d.value.path()).read_text()); assert report['allOK'] and report['extraValue']==0
    page.locator('#sales').fill('invalid'); assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert '整数' in page.locator('#status').inner_text()
    page.locator('#preset').select_option('us'); assert '計算完了' in page.locator('#status').inner_text()
    page.locator('#preset').select_option('jp')
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium sample, reserve apply, JSON content, invalidation, preset, 390px, zero JS errors and HTTP requests')
