from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
 errors=[];requests=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((p/'index.html').read_text())
 assert 'モデル内で成立' in page.locator('#summary').inner_text()
 assert '5' in page.locator('.kpis').inner_text()
 page.screenshot(path=str(p/'desktop.png'),full_page=True)
 page.get_by_role('button',name='見る').first.click()
 with page.expect_download() as d: page.locator('#save').click()
 obj=json.loads(Path(d.value.path()).read_text());assert obj['best']['nd']==2 and obj['selected']!=obj['best']
 page.locator('#budget').fill('1');assert page.locator('#save').is_disabled();page.locator('button[type=submit],#form button').first.click();assert '候補なし' in page.locator('#summary').inner_text()
 page.locator('#resetBtn').click();page.locator('#lo').fill('1.9');page.locator('#form button').first.click();assert '上下限' in page.locator('#summary').inner_text();assert page.locator('#save').is_disabled()
 page.locator('#resetBtn').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
 assert not errors,errors;assert not requests,requests
 b.close()
print('Chromium: direct HTML, selection, download, no solution, invalidation, invalid range, reset, 390px, no JS errors/network: PASS')
