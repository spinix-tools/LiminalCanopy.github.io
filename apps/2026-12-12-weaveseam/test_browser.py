from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
 errors=[]; requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((p/'index.html').read_text())
 assert page.locator('#finite').inner_text()=='0'
 assert page.locator('#cyclic').inner_text()=='4'
 assert page.locator('#seam').inner_text()=='4'
 assert page.locator('#longest').inner_text()=='4'
 page.screenshot(path=str(p/'desktop.png'),full_page=True)
 orig=page.locator('#draft').input_value()
 page.get_by_role('button',name='適用',exact=True).first.click()
 assert int(page.locator('#cyclic').inner_text())<4
 page.locator('#undo').click();assert page.locator('#draft').input_value()==orig
 page.locator('#repeat').uncheck();assert page.locator('.cell').count()==24
 page.locator('.cell').first.click();assert page.locator('#draft').input_value()!=orig
 page.locator('#undo').click()
 with page.expect_download() as d:page.locator('#save').click()
 data=json.loads(Path(d.value.path()).read_text());assert data['cyclic']['count']==4
 page.locator('#draft').fill('invalid');assert page.locator('#output').is_hidden()
 page.locator('#analyze').click();assert '矩形' in page.locator('#error').inner_text()
 page.locator('#plain').click();assert page.locator('#cyclic').inner_text()=='0'
 page.locator('#draft').fill('11\n11');page.locator('#analyze').click();assert page.locator('#longest').inner_text()=='∞'
 page.locator('#sample').click();page.locator('#repeat').check();page.set_viewport_size({'width':390,'height':844})
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.screenshot(path=str(p/'mobile.png'),full_page=True)
 assert not errors and not requests,(errors,requests)
 print('Chromium: sample, repair, undo, toggle, cell edit, JSON, invalid input, unbounded float, 390px width, no errors/network: PASS')
 b.close()
