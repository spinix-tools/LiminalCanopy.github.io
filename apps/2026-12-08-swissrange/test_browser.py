from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '81' in page.locator('#count').inner_text()
    assert page.locator('#rows tr').count()==8
    page.select_option('#who','5');page.select_option('#which','worst');assert '選手5' in page.locator('#witness').inner_text()
    with page.expect_download() as dl:page.click('#export')
    data=json.loads(Path(dl.value.path()).read_text());assert data['result']['total']==81
    page.fill('#games','1,1,1,1');assert not page.locator('#results').is_visible();page.click('#run');assert '自己' in page.locator('#status').inner_text() or '偶数' in page.locator('#status').inner_text()
    page.click('#reset');page.select_option('#order','');page.click('#run');assert page.locator('#rows tr').count()==8
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.set_viewport_size({'width':1200,'height':900});page.click('#reset');page.screenshot(path=str(root/'desktop.png'),full_page=True)
    browser.close()
print('Chromium: sample, witness, JSON download, invalidation, error, reset, rule change, mobile layout, zero HTTP/JS errors PASS')
