from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[]; http=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:http.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content(Path(__file__).with_name('index.html').read_text());page.locator('#moves button').filter(has_text='[5]').click();assert 'More dice' in page.locator('#notice').inner_text();page.locator('#hint').click();assert page.locator('#moves .bad').count()==1;page.locator('#moves .good').click();assert 'Max 1' in page.locator('#status').inner_text();page.locator('#moves .good').click();assert 'Turn complete' in page.locator('#status').inner_text();page.locator('#undo').click();assert 'Max 1' in page.locator('#status').inner_text();page.locator('#reset').click();assert 'Max 2' in page.locator('#status').inner_text()
 for i in range(6):
  page.locator('#preset').select_option(str(i));page.locator('#hint').click();steps=0
  while page.locator('#moves .good').count():
   page.locator('#moves .good').first.click();steps+=1;assert steps<=4
  assert 'Turn complete' in page.locator('#status').inner_text()
 page.locator('summary').click();page.locator('#custom').fill('{bad');page.locator('#apply').click();assert page.locator('#notice').inner_text();page.locator('#custom').fill('{"own":{"3":1},"opp":{"24":1},"bar":0,"dice":[6,1]}');page.locator('#apply').click();assert 'Custom position' in page.locator('#desc').inner_text();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors and not http;print('Chromium: six presets, rejected move, reveal, undo, reset, JSON invalid/valid, 390px, no JS errors or HTTP requests: PASS');b.close()
