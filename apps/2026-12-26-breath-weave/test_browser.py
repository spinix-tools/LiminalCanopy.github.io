from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None);page.set_content(Path(__file__).with_name('index.html').read_text());assert '12' in page.locator('#stats').inner_text();assert '人数条件適合' in page.locator('#summary').inner_text();page.get_by_label('B start').select_option('2');assert '目標未達' in page.locator('#summary').inner_text();page.locator('#best').click();assert '人数条件適合' in page.locator('#summary').inner_text();
 with page.expect_download() as d:page.locator('#save').click()
 assert json.loads(Path(d.value.path()).read_text())['result']['shortage']==0
 page.locator('#minimum').fill('99');assert page.locator('#result').is_hidden();page.locator('#run').click();assert '範囲外' in page.locator('#error').inner_text();page.locator('#sample').click();assert page.locator('#result').is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors and not requests;(b.close());print('Chromium: sample, what-if, optimal restore, JSON download, validation, reset, 390px, no page errors or HTTP requests: passed')
