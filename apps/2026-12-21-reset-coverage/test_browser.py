from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['10','2']
    assert page.locator('table').count()==2
    assert page.locator('tbody tr').count()==14
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#walls').fill('W|1,2,3|3,2,1|1|2|0|0')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('.metric strong').count()==2
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text())
    assert data['input']['w'][0]['name']=='W' and len(data['A']['rows'])==7
    page.locator('#walls').fill('W|1,2,3|3,2,1|1|1|0|0')
    page.locator('#run').click()
    assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#walls').fill('<img src=x onerror=alert(1)>|1,2,3|3,2,1|1|2|0|0')
    page.locator('#run').click()
    assert page.locator('#out img').count()==0 and '<img src=x' in page.locator('#out').inner_text()
    page.locator('#sample').click()
    assert page.locator('.metric strong').all_text_contents()==['10','2']
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML injection, sample, mobile 390px, edits, invalidation, JSON download, invalid input, HTML escaping, reset; 0 page errors, 0 HTTP requests')
