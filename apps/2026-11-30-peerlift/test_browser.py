from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['2.1.0','5','2']
    assert page.locator('#rows tr').count()==5
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    assert json.loads(dl.value.path().read_text())['best']['changes']==['renderer','charts']
    page.fill('#target','3.0.0'); assert page.locator('#save').is_disabled(); page.click('#run'); assert page.locator('#stats b').first.inner_text()=='なし'
    page.fill('#target','2.0.0-beta'); page.click('#run'); assert page.locator('#save').is_disabled(); assert '安定版' in page.locator('#message').inner_text()
    page.click('#sample'); page.fill('#plugins','<img src=x onerror=alert(1)>\t^1\t^2\t1'); page.click('#run'); assert page.locator('#rows img').count()==0; assert '<img' in page.locator('#rows').inner_text()
    page.click('#sample'); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: sample, download, changed input, no solution, validation, HTML text safety, 390px; zero JS errors/HTTP requests')
    browser.close()
