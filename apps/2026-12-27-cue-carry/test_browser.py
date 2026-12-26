from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert 'Track: 3件 / Cue Only: 1件' in page.locator('#summary').inner_text()
    assert page.locator('#table tbody tr').count()==7
    page.locator('#filter').check(); assert page.locator('#table tbody tr').count()==3
    with page.expect_download() as d: page.locator('#only').click()
    assert Path(d.value.path()).read_text().splitlines()[3]=='3,40,-,60'
    page.locator('#level').fill('40'); assert page.locator('#output').is_hidden()
    page.locator('#run').click(); assert 'Track: 0件 / Cue Only: 0件' in page.locator('#summary').inner_text()
    page.locator('#source').fill('cue,A\n1,101'); assert page.locator('#run').is_disabled()
    page.locator('#sample').click(); assert page.locator('#output').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium HTML insertion, filter, CSV download, input invalidation, rejection, reset, 390px, zero errors/HTTP requests')
