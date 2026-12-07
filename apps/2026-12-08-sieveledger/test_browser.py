from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':850},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '保証' in page.locator('#status').inner_text()
    assert page.locator('#missing').inner_text()=='50.00 g'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#conflict').click()
    assert '同時成立する配分なし' in page.locator('#status').inner_text()
    assert page.locator('#body').inner_text().count('未確定')==2
    with page.expect_download() as d:page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['verdict']=='impossible'
    page.locator('#total').fill('10');assert page.locator('#output').is_hidden()
    page.locator('#run').click();assert '超過' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium direct HTML, samples, download, invalidation, error, mobile width, no external HTTP/JS errors PASS')
