from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#last').inner_text()=='0.000%〜5.556%'
    page.locator('#observed').click(); assert page.locator('#last').inner_text()=='0.000%〜0.556%'
    assert page.locator('#rows tr').count()==3
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['rows'][-1]['old']==[0,100]
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#data').fill('2,4');assert page.locator('#result').is_hidden();page.locator('#run').click();assert '矛盾' in page.locator('#status').inner_text()
    page.locator('#data').fill('<script>alert(1)</script>');page.locator('#run').click();assert page.locator('#result').is_hidden()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: samples, JSON download, invalidation, rejection, 390px, 0 page errors/HTTP requests: PASS')
