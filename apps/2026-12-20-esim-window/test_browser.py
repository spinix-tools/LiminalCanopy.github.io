from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True); errs=[]; req=[];page.on('pageerror',lambda e:errs.append(str(e)));page.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content(Path(__file__).with_name('index.html').read_text());
 assert '安全幅内' in page.locator('#stats').inner_text();page.click('#risk');assert '開通次第' in page.locator('#stats').inner_text();page.fill('#buffer','100');assert page.locator('#result').is_hidden();page.click('#run');assert '不足・不成立' in page.locator('#stats').inner_text();page.click('#demo');
 with page.expect_download() as d:page.click('#save')
 assert json.loads(Path(d.value.path()).read_text())['status']=='safe';page.fill('#legs','broken');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#result').is_hidden();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errs and not req;print('Chromium PASS set_content, safe/risk/fail, invalidation, invalid input, JSON, 390px, 0 JS errors/HTTP');b.close()
