from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['6','4','1','3']
    page.select_option('#filter','bad');assert page.locator('#rows tr').count()==3
    with page.expect_download() as dl: page.click('#save')
    report=json.loads(Path(dl.value.path()).read_text());assert report['summary']['newViolations']==3
    page.click('#swap');assert page.locator('#metrics strong').all_text_contents()==['6','4','0','0']
    page.fill('#after','!invalid @demo/core');assert page.locator('#output').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run');assert '未対応' in page.locator('#error').inner_text()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.set_viewport_size({'width':1280,'height':900});page.screenshot(path=str(root/'desktop.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: sample, filter, download, swap, stale result invalidation, unsupported input, mobile layout; 0 page errors / external HTTP requests')
