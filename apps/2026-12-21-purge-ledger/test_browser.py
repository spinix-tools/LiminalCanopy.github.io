from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    assert '510 mm³' in page.locator('#metrics').inner_text()
    assert page.locator('#rows tr').count()==4
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#trial').fill('0,500,-\n100,0,-\n-,250,0')
    assert page.locator('#out').is_hidden()
    page.locator('#run').click()
    assert '−' in page.locator('#metrics').inner_text() or '-90 mm³' in page.locator('#metrics').inner_text()
    page.locator('#base').fill('0,-,250\n120,0,180\n200,300,0');page.locator('#run').click()
    assert '全体の差分は未確定' in page.locator('#coverage').inner_text()
    page.locator('#mode').select_option('counts');page.locator('#route').fill('0,3,2\n3,0,0\n2,0,0');page.locator('#run').click()
    assert '7/10' in page.locator('#coverage').inner_text()
    with page.expect_download() as d:page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['count']==10 and data['compared']==7
    page.locator('#route').fill('x');page.locator('#run').click();assert page.locator('#out').is_hidden() and page.locator('#error').inner_text()
    page.locator('#sample').click();assert '+510 mm³' in page.locator('#metrics').inner_text()
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium set_content, 390px, sample, edits, negative delta, missing data, counts mode, JSON download, invalid input, reset; 0 page errors / HTTP requests.')
