from playwright.sync_api import sync_playwright
from pathlib import Path
import json, shutil
p=Path(__file__).with_name('index.html')
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=shutil.which('chromium') or None,args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True); errors=[]; requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
 page.set_content(p.read_text()); print("HTML set_content")
 assert '1,900' in page.locator('#plans').inner_text();assert '2,200' in page.locator('#plans').inner_text();page.locator('#owned').fill('99');assert page.locator('#results').is_hidden();page.locator('#run').click();assert 'Out of range' in page.locator('#status').inner_text();page.locator('#sample').click();assert page.locator('#results').is_visible()
 with page.expect_download() as di: page.locator('#export').click()
 data=json.loads(Path(di.value.path()).read_text());assert data['result']['cheap']['cost']==1900
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors and not requests,(errors,requests)
 print('PASS Chromium: sample, invalidation, invalid input, reset, JSON download, 390px, 0 JS errors, 0 HTTP requests'); b.close()
