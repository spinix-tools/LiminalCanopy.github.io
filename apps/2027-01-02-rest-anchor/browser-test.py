from pathlib import Path
from playwright.sync_api import sync_playwright
import json,struct
here=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':850},accept_downloads=True)
 errors=[];network=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((here/'index.html').read_text())
 assert '1920' in page.locator('#metrics').inner_text()
 assert '-8' in page.locator('#drift').inner_text()
 with page.expect_download() as d: page.click('#save')
 data=Path(d.value.path()).read_bytes(); assert data[-5:]==bytes([0x83,0x60,0xff,0x2f,0]);assert struct.unpack('>I',data[18:22])[0]==len(data)-22
 with page.expect_download() as d: page.click('#report')
 report=json.loads(Path(d.value.path()).read_text());assert report['target']==1920 and report['repairable']
 page.fill('#beats','2');assert page.locator('#save').is_disabled();assert 'イベント' in page.locator('#status').inner_text()
 page.locator('#file').set_input_files({'name':'fixed.mid','mimeType':'audio/midi','buffer':data});page.wait_for_function("document.getElementById('source').textContent.includes('480 PPQ')")
 page.fill('#beats','3');assert page.locator('#save').is_disabled();page.check('#shrink');assert page.locator('#save').is_enabled()
 page.locator('#file').set_input_files({'name':'bad.mid','mimeType':'audio/midi','buffer':b'bad'});page.wait_for_function("document.getElementById('status').textContent.includes('サイズ')");assert page.locator('#save').is_disabled() and page.locator('#report').is_disabled()
 page.click('#demo');assert page.locator('#save').is_enabled()
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 assert not errors and not network,(errors,network)
 print('Chromium: downloads, file upload, target/shrink guards, invalidation, mobile width, no errors/HTTP passed')
 b.close()
