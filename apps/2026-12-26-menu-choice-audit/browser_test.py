from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#rows tr').count()==4
    page.select_option('#filter','all');assert page.locator('#rows tr').count()==8
    with page.expect_download() as d: page.click('#save')
    assert len(Path(d.value.path()).read_text().splitlines())==9
    page.fill('#rulesB','bad');assert page.is_disabled('#save')
    page.click('#run');assert 'Four fields' in page.locator('#error').inner_text()
    page.click('#sample');assert page.locator('#rows tr').count()==8
    assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
    assert not errors and not external
    b.close()
print('Chromium: demo, filter, export, stale result, invalid input, reset, mobile width, no errors/network passed')
