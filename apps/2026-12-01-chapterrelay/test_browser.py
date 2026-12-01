from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#length').inner_text()=='00:09:05.000'
    assert page.locator('#review').inner_text()=='2'
    assert page.locator('#export').is_disabled()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#omit').check()
    with page.expect_download() as event: page.locator('#export').click()
    data=json.loads(Path(event.value.path()).read_text())
    assert [x['startTime'] for x in data['chapters']]==[15,75,195,425]
    with page.expect_download() as event: page.locator('#txt').click()
    assert '00:07:05.000' in Path(event.value.path()).read_text()
    with page.expect_download() as event: page.locator('#audit').click()
    assert len(json.loads(Path(event.value.path()).read_text())['rows'])==6
    page.locator('#chapters').fill('0 <img src=x onerror=alert(1)>')
    assert page.locator('#results').is_hidden()
    page.locator('#run').click()
    assert page.locator('#rows img').count()==0
    page.locator('#edits').fill('5,2,0');page.locator('#run').click()
    assert page.locator('#results').is_hidden()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not remote,(errors,remote)
    browser.close()
print('PASS: HTML set_content, sample, 3 downloads, stale-state invalidation, HTML safety, invalid edit, 390px layout, zero JS errors/HTTP requests')
