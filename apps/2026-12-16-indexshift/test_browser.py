from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['13','4','2']
    assert page.locator('tbody tr').first.inner_text().split('\t')==['海岸','2, 4-9','2, 6-7, 11-13','7']
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['rows'][0]['pairs'][4]==[7,None]
    with page.expect_download() as d: page.locator('#draft').click()
    assert '灯台\t—\t[要確認: 旧 7]' in Path(d.value.path()).read_text()
    page.locator('#blocks').fill('1-3\n3'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '重複' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#entries').fill('<script>\t1');page.locator('#run').click();assert page.locator('tbody td').first.inner_text()=='<script>'
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, JSON/TXT downloads, duplicate rejection, stale result invalidation, literal rendering, 390px; 0 JS errors / HTTP requests')
