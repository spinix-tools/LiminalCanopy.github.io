from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['76','53','30.3%']
    assert page.locator('#steps tr').count()==3
    assert page.locator('#steps tr').first.locator('td').nth(1).inner_text()=='C'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['score']==53
    page.locator('#tasks').fill('T,1,missing');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert '不明' in page.locator('#error').inner_text()
    page.locator('#boxes').fill('X,10\nY,1');page.locator('#tasks').fill('T,1,Y');page.locator('#run').click()
    assert page.locator('#stats strong').all_text_contents()==['11','1','90.9%']
    page.locator('#sample').click();assert page.locator('#stats strong').all_text_contents()==['76','53','30.3%']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, optimization, edits, invalidation, input error, JSON download, reset, 390px, no JS errors or HTTP requests.')
