from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats').inner_text().find('2 / 9')>=0
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['changes']==2 and data['sequence']==data['sequence'][::-1]
    page.locator('#locks').fill('1,9,4,6'); assert page.locator('#result').is_hidden()
    page.locator('#s1').fill('0');page.locator('#solve').click();assert 'ありません' in page.locator('#status').inner_text()
    page.locator('#locks').fill('99');page.locator('#solve').click();assert '不正' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#result').is_visible()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium set_content, sample, JSON, invalidation, infeasible/invalid inputs, reset, mobile, zero external HTTP and JS errors passed')
