from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1100,'height':820},accept_downloads=True);errors=[];requests=[];page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None);page.set_content((root/'index.html').read_text());assert page.locator('#stats').inner_text()=='不一致 46 / 競合 0 / 境界外 0';page.screenshot(path=str(root/'desktop.png'));page.click('#fixed');
 with page.expect_download() as info: page.click('#png')
 png=Path(info.value.path());assert png.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n';page.locator('#file').set_input_files({'name':'fixed.png','mimeType':'image/png','buffer':png.read_bytes()});page.wait_for_function("document.querySelector('#status').textContent.includes('画像読込完了')");page.click('#run');assert '不一致 0' in page.locator('#stats').inner_text()
 with page.expect_download() as info: page.click('#json')
 report=json.loads(Path(info.value.path()).read_text());assert sum(r['mismatch'] for r in report['rows'])==0
 page.fill('#pad','2');assert page.locator('#png').is_disabled();page.click('#run');assert '競合 10' in page.locator('#stats').inner_text() or int(page.locator('#stats').inner_text().split('競合 ')[1].split(' ')[0])>0
 page.fill('#rects','[]');page.click('#run');assert '入力エラー' in page.locator('#status').inner_text();page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True);assert not errors and not requests,(errors,requests);b.close();print('PASS: inline HTML, PNG export/reimport, JSON, invalidation, conflict, invalid input, mobile width, no JS errors or HTTP requests')
