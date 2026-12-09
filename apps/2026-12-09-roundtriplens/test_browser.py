from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#metrics strong').all_text_contents()==['3','7','1','2']
    page.locator('#filter').select_option('equal')
    assert page.locator('#changes tbody tr').count()==2
    with page.expect_download() as dl:page.locator('#download').click()
    report=json.loads(Path(dl.value.path()).read_text())
    assert len(report['changes'])==7 and report['collisions'][0]['before']==['00123','123']
    page.locator('#filter').select_option('all')
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#before').fill('id,x\na,"oops')
    assert page.locator('#out').is_hidden()
    page.locator('#run').click();assert '引用符' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#out').is_visible()
    page.locator('#before').fill('id,x\na,<img src=x onerror=alert(1)>')
    page.locator('#after').fill('id,x\na,ok');page.locator('#numeric').fill('');page.locator('#run').click()
    assert page.locator('#changes img').count()==0 and '<img' in page.locator('#changes').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser: sample, filter, JSON, invalidation, invalid CSV, reset, literal HTML, mobile, no exceptions/HTTP passed')
