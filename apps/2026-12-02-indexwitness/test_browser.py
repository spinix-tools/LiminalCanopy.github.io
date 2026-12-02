from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#report').is_visible()
    assert page.locator('#stats b').all_text_contents()==['6','2','3']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#filter').select_option('issue'); assert page.locator('#rows article').count()==3
    page.locator('#query').fill('土壌'); assert page.locator('#rows article').count()==1
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text());assert len(data)==7
    assert next(r for r in data if r['term']=='土壌')['after']['status']=='cycle'
    page.locator('#next').fill('A\nA');assert not page.locator('#report').is_visible()
    page.locator('#run').click();assert '重複' in page.locator('#error').inner_text()
    page.locator('#sample').click();page.locator('#swap').click();assert page.locator('#report').is_visible()
    page.locator('#old').fill('<img src=x onerror=alert(1)>\t1');page.locator('#next').fill('<img src=x onerror=alert(1)>\t1');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: Chromium actual HTML, filters, JSON download, invalidation, invalid input, swap, HTML escaping, 390px, zero HTTP requests and JS errors')
