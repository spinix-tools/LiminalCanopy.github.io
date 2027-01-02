from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '14 拍' in page.locator('#strict').inner_text()
    assert page.locator('#front tr').count()==4
    page.select_option('#pick','2'); assert '途中切替' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.click('#export')
    assert len(Path(d.value.path()).read_text().splitlines())==10
    page.fill('#deadline','1'); assert page.locator('#results').is_hidden(); page.click('#run'); assert page.locator('#strict').inner_text()=='期限内なし'
    page.fill('#clips','A,2,1,1,1'); page.click('#run'); assert page.locator('#count').inner_text()=='0'; assert page.locator('#export').is_disabled()
    page.fill('#clips','bad'); page.click('#run'); assert page.locator('#results').is_hidden()
    page.click('#reset'); assert '14 拍' in page.locator('#strict').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests
    browser.close()
print('Chromium HTML injection: sample, selection, CSV, invalidation, deadline, impossible, invalid input, reset, mobile, no errors/HTTP passed')
