from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=Path(__file__).with_name('index.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
 errors=[]; network=[];page.on('pageerror',lambda x: errors.append(str(x)));page.on('request',lambda x:network.append(x.url) if x.url.startswith(('https:','http:')) else None)
 page.set_content(p.read_text());page.locator('#toyB').fill('Toy A');page.locator('#start').click();assert 'distinct' in page.locator('#msg').inner_text();page.locator('#toyB').fill('Toy B');page.locator('#start').click();assert page.locator('#trial').is_visible()
 for sel in ['#left','#right','[data-out=none]','[data-out=unclear]','[data-out=skip]','#left']:page.locator(sel).click()
 assert not page.locator('#trial').is_visible();assert 'Clear 3' in page.locator('#summary').inner_text();assert page.locator('#log tr').count()==6
 page.locator('#undo').click();assert page.locator('#trial').is_visible();assert '5/6' in page.locator('#summary').inner_text();page.locator('#right').click()
 with page.expect_download() as d:page.locator('#save').click()
 data=json.loads(Path(d.value.path()).read_text());assert len(data['rows'])==6 and not data['demo'];assert data['rows'][2]['out']=='none';assert data['rows'][3]['out']=='unclear';assert data['rows'][4]['out']=='skip'
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.on('dialog',lambda d:d.accept());page.locator('#sample').click();assert page.locator('#demoFlag').is_visible();assert 'Clear 3' in page.locator('#summary').inner_text();assert 'Sample A: 2' in page.locator('#wins').inner_text();assert not errors and not network,(errors,network)
 print('Chromium: validation, six observations, undo, JSON export, demo, 390px, zero JS errors/HTTP(S) requests passed')
 b.close()
