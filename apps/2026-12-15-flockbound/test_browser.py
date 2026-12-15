from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
 errors=[]; requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((root/'index.html').read_text())
 assert '4〜9羽' in page.locator('#result').inner_text()
 page.screenshot(path=str(root/'desktop.png'),full_page=True)
 page.locator('#speed').fill('0');assert page.locator('#save').is_disabled()
 page.locator('#run').click();assert '9〜9羽' in page.locator('#result').inner_text()
 page.locator('#data').fill('0,0,,1');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
 page.locator('#sample').click();assert '4〜9羽' in page.locator('#result').inner_text()
 with page.expect_download() as d:page.locator('#save').click()
 assert json.loads(Path(d.value.path()).read_text())['lower']==4
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(root/'mobile.png'),full_page=True)
 assert not errors and not requests,(errors,requests)
 b.close()
print('Chromium: sample, zero speed, stale result, invalid input, reset, JSON download, mobile width PASS; JS errors 0; HTTP requests 0')
