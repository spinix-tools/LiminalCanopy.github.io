from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#reuse').inner_text()=='14'
    assert page.locator('#missing').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d:
        page.click('#save')
    report=json.loads(Path(d.value.path()).read_text())
    assert report['reuse']==14 and report['warnings']==1 and report['unit']=='0.1 mm'
    page.fill('#tol','4'); assert page.locator('#output').is_hidden()
    page.click('#run'); assert page.locator('#reuse').inner_text()=='15'
    page.fill('#rows','R: 20');page.click('#run');assert '190.0' in page.locator('#detail').inner_text()
    page.fill('#rows','F:');page.click('#run');assert page.locator('#missing').inner_text()=='4'
    page.fill('#target','15 15');page.click('#run');assert page.locator('#output').is_hidden() and '重複' in page.locator('#msg').inner_text()
    page.click('#reset');assert page.locator('#reuse').inner_text()=='14'
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium UI, JSON download, input invalidation, reverse orientation, empty/invalid rows, reset, 390px, no JS errors or HTTP(S) requests.')
