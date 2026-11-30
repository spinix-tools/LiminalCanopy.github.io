from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#results').is_visible()
    print('sample:',page.locator('#stats').inner_text(),page.locator('#summary').inner_text())
    page.locator('#rows button').first.click()
    assert 'palette' in page.locator('#activeB').inner_text()
    with page.expect_download() as dl: page.locator('#download').click()
    report=json.loads(Path(dl.value.path()).read_text()); assert len(report['worlds'])==6
    assert sum(len(x['added']) for x in report['rows'])>0
    page.locator('#swap').click(); assert page.locator('#results').is_visible()
    page.locator('#after').fill('x;k;undefined');assert not page.locator('#results').is_visible()
    page.locator('#run').click();assert '未定義' in page.locator('#error').inner_text()
    page.locator('#after').fill('<img src=x onerror=alert(1)>;k;*');page.locator('#run').click();assert page.locator('#activeB img').count()==0
    page.locator('#sample').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors
    assert not network,network
    browser.close()
print('PASS: inline HTML, witness, download, swap, invalidation, invalid input, literal HTML, mobile width, zero network/errors')
