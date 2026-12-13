from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '70.0–71.0%' in page.locator('#cards').inner_text()
    assert '50.0–91.0%' in page.locator('#cards').inner_text()
    assert '順序は確定できない' in page.locator('#decision').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.fill('#w1','3, 3, 2, 11.8')
    assert 'A が必ず多い' in page.locator('#decision').inner_text()
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text());assert data['difference']['verdict']=='A が必ず多い'
    page.fill('#t1','1');assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled();assert '超え' in page.locator('#error').inner_text()
    page.click('#reset');assert page.locator('#results').is_visible()
    page.fill('#hi','300');assert page.locator('#results').is_hidden()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('OK: default, robust ranking, JSON download, invalidation, reset, 390px overflow, 0 JS errors, 0 HTTP requests')
    browser.close()
