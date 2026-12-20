from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    assert page.locator('#rows tr').count()==3
    assert 'S1' in page.locator('#rows tr').first.inner_text()
    assert '−1件' in page.locator('#rows tr').nth(1).inner_text()
    page.locator('#rows tr').nth(2).get_by_role('button').click()
    assert 'S3' in page.locator('#detail').inner_text()
    with page.expect_download() as dl: page.locator('#export').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['result']['best']==2
    page.locator('#margin').fill('1000'); assert page.locator('#results').is_hidden()
    page.locator('#run').click(); assert 'ありません' in page.locator('#message').inner_text()
    page.locator('#urgent').fill('absent'); page.locator('#run').click(); assert 'ありません' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#rows tr').count()==3
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not remote,(errors,remote)
    browser.close()
print('PASS: Chromium set_content, selection, JSON download, invalidation, invalid inputs, reset, 390px, 0 JS errors/HTTP requests')
