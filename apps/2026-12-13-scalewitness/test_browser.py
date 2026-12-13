from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text(),wait_until='load')
    assert page.locator('#rows tr').count()==4
    assert '保証範囲あり' in page.locator('#cards').inner_text()
    page.locator('#use').click()
    assert '4 / 4' in page.locator('#trial').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    result=json.loads(Path(d.value.path()).read_text());assert len(result['checks'])==4 and all(x['state']=='guaranteed' for x in result['checks'])
    print('sample',result['a']['all'], 'factor',result['factor'])
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#split').click();assert '共通倍率なし' in page.locator('#cards').inner_text();assert page.locator('#use').is_disabled()
    page.locator('#data').fill('X,100,100,1,0');assert page.locator('#result').is_hidden();page.locator('#run').click();assert '可能範囲のみ' in page.locator('#cards').inner_text()
    page.locator('#factor').fill('151');assert page.locator('#save').is_disabled()
    page.locator('#data').fill('<script>alert(1)</script>');page.locator('#run').click();assert page.locator('#result').is_hidden() and '行目' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});page.locator('#sample').click();page.locator('#use').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    print('browser: sample, split, uncertainty, invalidation, invalid input, download, mobile width OK; 0 page errors / HTTP requests')
    browser.close()
