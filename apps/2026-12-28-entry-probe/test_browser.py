from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True); errors=[]; requests=[]
 page.on('pageerror',lambda e:errors.append(str(e))); page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((p/'index.html').read_text()); original=page.locator('#input').input_value();page.locator('#input').fill('A|B');page.click('#start');assert page.locator('#error').inner_text();page.locator('#input').fill(original);page.click('#start');assert page.locator('#trial').is_visible()
 for i in range(8):
  assert f'試行 {i+1} / 8' in page.locator('#counter').inner_text()
  if i==0:page.click('#reveal');assert page.locator('#hint').is_visible();page.click('#ok')
  elif i==1:page.click('#skip')
  else:page.click('#ok')
 assert page.locator('#rows tr').count()==4;assert page.locator('#result').is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 with page.expect_download() as d:page.click('#save')
 data=json.loads(Path(d.value.path()).read_text());assert len(data['logs'])==8 and data['logs'][0]['status']=='hint' and data['logs'][1]['status']=='skip';assert len(data['comparison'])==4
 page.click('#reset');assert page.locator('#setup').is_visible();page.click('#start');assert page.locator('#counter').inner_text().startswith('試行 1 / 8');assert not errors and not requests; b.close();print('browser checks passed')
