from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#gain').inner_text()=='256'
    assert page.locator('#loss').inner_text()=='384'
    assert page.locator('#over').inner_text()=='0'
    page.locator('#trace').click(); assert 'pass / 1' in page.locator('#detail').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['gain']==256 and data['loss']==384
    assert sum(x['size'] for x in data['rows'])==2**32
    page.locator('#only').uncheck(); assert page.locator('#rows tr').count()>3
    page.locator('#after').fill('example.test v=spf1 a -all'); assert page.locator('#download').is_disabled()
    page.locator('#run').click(); assert '非対応' in page.locator('#status').inner_text()
    page.locator('#after').fill('example.test v=spf1 include:example.test -all'); page.locator('#run').click(); assert page.locator('#over').inner_text()=='4,294,967,296'
    page.locator('#sample').click(); assert page.locator('#loss').inner_text()=='384'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Browser: sample, trace, download, filter, invalidation, rejection, cycle, reset, mobile, no exceptions or HTTP requests: passed')
