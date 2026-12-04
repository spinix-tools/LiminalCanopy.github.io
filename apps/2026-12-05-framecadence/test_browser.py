from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text().endswith('30 f')
    assert page.locator('#rows tr').count()==12
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#json')
    assert json.loads(Path(d.value.path()).read_text())['preserved']['total']==30
    with page.expect_download() as d: page.click('#csv')
    assert len(Path(d.value.path()).read_text().splitlines())==13
    page.click('#hard'); assert '最低 5' in page.locator('#note').inner_text()
    page.fill('#holds','1.5'); assert page.locator('#csv').is_disabled(); page.click('#run'); assert page.locator('#json').is_disabled()
    page.click('#sample'); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium sample, downloads, impossible case, invalidation, invalid input, 390px, no JS errors or HTTP requests')
