from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '2130 mm' in page.locator('#summary').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#conflict').click(); assert '共通範囲なし' in page.locator('#summary').inner_text(); assert '候補：4' in page.locator('#summary').inner_text()
    page.locator('#reset').click(); page.locator('#step').select_option('10'); assert page.locator('#export').is_disabled(); page.locator('#run').click(); assert '2130 mm' in page.locator('#summary').inner_text()
    with page.expect_download() as dl: page.locator('#export').click()
    result=json.loads(Path(dl.value.path()).read_text()); assert result['best']['s']==2130 and result['step']==10
    page.locator('#rows').fill('bad'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#export').is_disabled()
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium direct HTML, sample, conflict, reset, coarse step, invalidation, JSON download, invalid input, mobile overflow passed; no JS errors or external HTTP.')
