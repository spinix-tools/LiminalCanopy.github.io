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
    assert page.locator('#metrics strong').all_text_contents()==['5','1','6']
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    for _ in range(6): page.locator('#next').click()
    assert page.locator('#next').is_disabled()
    assert page.locator('#state').inner_text().splitlines()==['#1  B.txt','#2  C.txt','#3  A.txt','#4  5.jpg','#5  6.jpg','#6  keep.txt']
    with page.expect_download() as d: page.locator('#save').click()
    assert len(json.loads(Path(d.value.path()).read_text())['steps'])==6
    page.locator('#reset').click(); assert '0 / 6' in page.locator('#progress').inner_text()
    page.locator('#mapping').fill('a\tb\nb'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '最終名が衝突' in page.locator('#status').inner_text()
    page.locator('#mapping').fill('A.txt\ta.txt');page.locator('#mode').select_option('fold');page.locator('#run').click();assert page.locator('#metrics strong').all_text_contents()==['1','1','2']
    page.locator('#mapping').fill('x\t<script>');page.locator('#run').click();assert '非対応' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: 6-step simulation, JSON download, reset, collision, fold, invalidation, mobile 390px; 0 page errors / HTTP requests')
