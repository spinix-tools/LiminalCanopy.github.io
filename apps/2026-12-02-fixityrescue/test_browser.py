from pathlib import Path
from tempfile import TemporaryDirectory
import json, hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p, TemporaryDirectory() as temp:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':950},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda req: external.append(req.url) if req.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats .stat strong').all_text_contents()==['1','1','8']
    page.locator('#loss').select_option('B')
    assert '2件' in page.locator('#scenario').inner_text()
    page.locator('#filter').select_option('risk')
    assert page.locator('#rows tr').count()==2
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text())
    assert data['unavailable']==2 and data['loss']=='B'
    page.locator('#manifest0').fill('bad')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert 'SHA-256' in page.locator('#message').inner_text()
    page.locator('#sample').click()
    folder=Path(temp)/'sample';folder.mkdir();(folder/'日本.txt').write_bytes(b'abc');(folder/'sub').mkdir();(folder/'sub'/'empty').touch()
    page.locator('input[type=file]').nth(0).set_input_files(str(folder))
    page.get_by_text("読取完了。監査を実行してください。",exact=True).wait_for()
    val=page.locator('#manifest0').input_value()
    assert hashlib.sha256(b'abc').hexdigest()+'\t日本.txt' in val
    assert hashlib.sha256(b'').hexdigest()+'\tsub/empty' in val
    page.locator('#sample').click()
    page.locator('select[aria-label="複製 B の障害グループ"]').select_option('A')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    page.locator('#loss').select_option('A')
    assert '3件' in page.locator('#scenario').inner_text()
    page.locator('#sample').click()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not external,external
    browser.close()
print('Chromium set_content, sample, domain loss, filter, JSON download, invalidation, invalid input, real folder SHA-256 (2 files), 390px layout, zero JS errors / HTTP requests: PASS')
