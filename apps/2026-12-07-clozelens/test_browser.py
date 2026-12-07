from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((base/'index.html').read_text())
    assert [page.locator('#'+k).inner_text() for k in ('count','flagged','matches')]==['5','4','4']
    page.locator('#cards').select_option('3'); assert 'ヒント' in page.locator('.finding').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert len(data['cards'])==5 and data['cards'][3]['findings'][0]['type']=='hint'
    page.locator('#notes').fill('{{c1::x}} <img src="https://example.invalid/x" onerror="alert(1)">'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#detail img').count()==0 and 'onerror' in page.locator('#detail').inner_text()
    page.locator('#notes').fill('{{c1::x'); page.locator('#run').click(); assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click(); assert page.locator('#count').inner_text()=='5'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML content, initial counts, selection, JSON download, stale results, literal markup, invalid input, reset, mobile width; no page errors or HTTP requests')
