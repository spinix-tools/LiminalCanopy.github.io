from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '19件' in page.locator('#status').inner_text()
    assert '25.00%' in page.locator('#summary').inner_text()
    assert page.locator('#charts svg').count()==2
    page.select_option('#choice','1');assert '53.33%' in page.locator('#cards').inner_text()
    page.select_option('#choice','0');page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.click('#save')
    result=json.loads(Path(d.value.path()).read_text());assert result['n']==19 and result['results'][0]['multi']==500
    page.fill('#data','0, 2');assert page.locator('#save').is_disabled();page.fill('#widths','1');page.click('#run');assert '100.00%' in page.locator('#summary').inner_text()
    page.fill('#data','<img src=x onerror=alert(1)>');page.click('#run');assert page.locator('#status').get_attribute('class')=='error' and page.locator('img').count()==0
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium inline HTML, sample, width selection, JSON download, stale result clearing, invalid input, 390px viewport, no HTTP or JS errors.')
