from pathlib import Path
from tempfile import TemporaryDirectory
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '到達可能' in page.locator('#original').inner_text()
    assert '探索完了' in page.locator('#sorted').inner_text()
    page.click('#last');assert '循環: T1 → T2 → T1' in page.locator('#edges').inner_text()
    page.click('#prev');assert '循環:' not in page.locator('#edges').inner_text()
    page.click('#next');assert '循環:' in page.locator('#edges').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as download:page.click('#download')
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'result.json';download.value.save_as(str(path));j=json.loads(path.read_text());assert j['report'][0]['deadlock'] and not j['report'][1]['deadlock'];assert len(j['report'][0]['trace'])==3
    page.click('#gate');assert '探索完了' in page.locator('#original').inner_text()
    page.click('#ring');page.click('#last');assert 'T1 → T2 → T3 → T1' in page.locator('#edges').inner_text()
    page.select_option('#which','1');assert page.locator('#next').is_disabled()
    page.fill('#input','A A\nB');assert not page.locator('#results').is_visible();page.click('#run');assert page.locator('#error').inner_text();assert not page.locator('#results').is_visible()
    page.click('#reset');page.click('#last');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: default, replay, 3-cycle, gate, sort, download, invalidation, invalid input, mobile width; 0 JS errors, 0 HTTP requests: PASS')
