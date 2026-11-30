from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#exp').inner_text()=='21.83 分'
    assert page.locator('#mid').inner_text()=='44.00 分'
    assert 'c05' in page.locator('#next').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#good').click(); assert '残り 3 / 8' in page.locator('#remaining').inner_text()
    page.locator('#undo').click(); assert '残り 8 / 8' in page.locator('#remaining').inner_text()
    while page.locator('#bad').is_enabled():page.locator('#bad').click()
    assert 'c01' in page.locator('#next').inner_text()
    with page.expect_download() as dl:page.locator('#save').click()
    report=json.loads(Path(dl.value.path()).read_text());assert report['l']==report['r']==0 and report['history']
    page.locator('#data').fill('bad input');assert page.locator('#result').is_hidden();page.locator('#run').click();assert page.locator('#status').get_attribute('class')=='error'
    page.locator('#data').fill('<img src=x onerror=alert(1)>,1,1');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#reset').click();page.locator('#mode').select_option('worst');assert page.locator('#result').is_hidden();page.locator('#run').click();assert page.locator('#worst').inner_text()=='44.00 分'
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: initial, good/bad, undo, JSON download, invalidation, invalid input, HTML escaping, objective, mobile, no external HTTP/JS errors: PASS')
