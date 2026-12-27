from playwright.sync_api import sync_playwright
from pathlib import Path
import json, shutil
p=Path(__file__).with_name('index.html')
with sync_playwright() as w:
 b=w.chromium.launch(headless=True,executable_path=shutil.which('chromium'),args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True); errors=[]; requests=[]; page.on('pageerror',lambda e:errors.append(str(e))); page.on('request',lambda r:requests.append(r.url));page.set_content(p.read_text());assert page.locator('#rows tr').count()==6;print(page.locator('#status').inner_text()); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.locator('#swap').click();assert page.locator('#rows tr').count()==6;page.locator('#bindings').fill('bad');assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#status').inner_text().startswith('設定');page.locator('#reset').click();
 with page.expect_download() as d: page.locator('#save').click()
 data=json.loads(Path(d.value.path()).read_text());assert len(data['report'])==6;assert not errors and not requests,(errors,requests);print('browser PASS: sample, swap, invalidation, invalid input, reset, JSON, mobile overflow, no exceptions/network');b.close()
