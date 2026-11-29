from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert '2400 mm' in page.locator('#result').inner_text()
    assert '3片を確保' in page.locator('#result').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text()); assert data['count']==3 and data['waste']==0
    page.fill('#stock','A,600,0'); assert page.locator('#save').is_disabled(); assert page.locator('#result').is_hidden()
    page.click('#run'); assert '0片を確保' in page.locator('#result').inner_text()
    page.fill('#stock','A,600,600'); page.click('#run'); assert '範囲外' in page.locator('#message').inner_text(); assert page.locator('#save').is_disabled()
    page.fill('#stock','<img src=x onerror=alert(1)>,1600,0'); page.click('#run'); assert page.locator('#result img').count()==0
    page.click('#reset'); assert '2400 mm' in page.locator('#result').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    print('PASS: Chromium inline, download, edit invalidation, insufficient stock, validation, HTML escaping, reset, 390px, 0 JS errors / external HTTP requests')
    browser.close()
