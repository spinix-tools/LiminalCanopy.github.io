from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); page.locator('#results').wait_for()
    initial=page.locator('#exact').inner_text(); assert initial.endswith('%')
    assert float(page.locator('#gap').inner_text().split()[0])>0
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#ranking button').first.click(); assert page.locator('#exact').inner_text()!=initial; assert page.locator('#total').input_value()=='40'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['base']['p']>0 and sum(t['count'] for t in data['types'])==40
    page.locator('#need').fill('Z'); assert not page.locator('#results').is_visible(); page.locator('#run').click(); assert 'A〜D' in page.locator('#error').inner_text()
    page.locator('#reset').click(); page.locator('[aria-label="1 name"]').fill('<img src=x onerror=alert(1)>'); page.locator('#run').click(); assert page.locator('#ranking img').count()==0
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not remote,(errors,remote)
    browser.close()
print('Chromium: load, swap, JSON, invalidation, input rejection, text safety, mobile width, no exceptions or HTTP requests: PASS')
