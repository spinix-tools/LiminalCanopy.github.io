from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
 errors=[]; requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((root/'index.html').read_text(encoding='utf-8'))
 assert '在庫充足' in page.locator('#status').inner_text()
 assert page.locator('#rows tr').count()==5
 page.screenshot(path=str(root/'desktop.png'),full_page=True)
 page.locator('#reps').fill('2');assert page.locator('#output').is_hidden()
 page.get_by_text('計算する').click();assert '在庫不足' in page.locator('#status').inner_text()
 with page.expect_download() as d:page.locator('#csv').click()
 assert len(Path(d.value.path()).read_text(encoding='utf-8-sig').splitlines())==11
 with page.expect_download() as d:page.locator('#json').click()
 import json
 assert json.loads(Path(d.value.path()).read_text())['r']['shortB']==125
 page.locator('#ratios').fill('0,,100');page.get_by_text('計算する').click();assert page.locator('#output').is_hidden() and page.locator('#error').inner_text()
 page.get_by_text('初期値に戻す').click();page.locator('#output').wait_for(state='visible');assert '在庫充足' in page.locator('#status').inner_text()
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.screenshot(path=str(root/'mobile.png'),full_page=True)
 assert not errors and not requests,(errors,requests)
 b.close();print('Chromium set_content, CSV/JSON downloads, invalidation, invalid input, reset, mobile width, zero errors/HTTP requests: PASS')
