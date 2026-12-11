from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
 errors=[];network=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((p/'index.html').read_text())
 assert '68人' in page.locator('#metrics').inner_text()
 assert page.locator('#rows tr').count()==7
 page.screenshot(path=str(p/'desktop.png'),full_page=True)
 page.click('#apply');assert page.input_value('#planned')=='68';assert '全欠員条件で目標達成' in page.locator('#summary').inner_text()
 with page.expect_download() as d:page.click('#export')
 result=json.loads(Path(d.value.path()).read_text());assert result['pass'] and result['recommended']==68
 page.fill('#assumed','30');assert not page.locator('#output').is_visible();page.click('button[type=submit]');assert '入力範囲' in page.locator('#error').inner_text()
 page.select_option('#mode','difference');page.click('button[type=submit]');assert page.locator('#output').is_visible();assert '≥' in page.locator('#rows').inner_text()
 page.click('#resetBtn');assert page.input_value('#planned')=='60';assert page.input_value('#mode')=='similarity';page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
 assert not errors and not network,(errors,network)
 b.close();print('Chromium: initial, apply, download, invalidation, error, difference, reset, 390px, no external HTTP or JS errors PASS')
