from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1000,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); assert '44.4444' in page.locator('#metrics').inner_text(); assert '60 ～ 70' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#broken').click(); assert '整合する行：3' in page.locator('#details').inner_text()
    page.locator('#sample').click(); page.locator('#query').fill('2400'); assert not page.locator('#result').is_visible(); page.locator('#run').click(); assert '外挿' in page.locator('#details').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['querySeconds']==2400 and data['model']['outside']
    page.locator('#marks').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text() and not page.locator('#result').is_visible()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium set_content, samples, edit invalidation, validation, JSON download, 390px, no JS errors or HTTP requests: PASS')
