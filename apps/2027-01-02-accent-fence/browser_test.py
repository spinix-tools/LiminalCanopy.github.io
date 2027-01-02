from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True); errors=[]; requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url));page.set_content(Path(__file__).with_name('index.html').read_text());assert page.locator('.step').count()==16;assert '-16' in page.locator('#result').inner_text();assert '20' in page.locator('#result').inner_text()
 page.click('#safePlay');page.wait_for_timeout(300);assert '再生中' in page.locator('#audioStatus').inner_text();page.click('#stop');assert not page.locator('#audioStatus').inner_text()
 with page.expect_download() as dl:page.click('#safeMidi')
 assert dl.value.path().read_bytes()[:4]==b'MThd'
 with page.expect_download() as dl:page.click('#json')
 assert json.loads(dl.value.path().read_text())['design']['safeGap']>=20
 page.locator('#gap').fill('100');assert page.locator('#safePlay').is_disabled();page.locator('#gap').fill('20');assert page.locator('#safePlay').is_enabled();assert page.evaluate('document.documentElement.scrollWidth === innerWidth');assert not errors, errors;assert not [r for r in requests if r.startswith('http')];print('Chromium UI/audio start-stop/MIDI/JSON/infeasible/mobile/no HTTP: PASS');b.close()
