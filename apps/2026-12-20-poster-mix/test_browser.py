import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; http=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:http.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '550' in page.locator('#summary').inner_text() and '640' in page.locator('#summary').inner_text()
    assert page.locator('#tiles tr').count()==7
    page.locator('#plans button').first.click(); assert page.locator('#tiles tr').count()==8
    with page.expect_download() as d: page.locator('#csv').click()
    csv=Path(d.value.path()).read_text(encoding='utf-8-sig'); assert len(csv.splitlines())==9
    page.locator('#w').fill('0'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#tiles tr').count()==7
    page.locator('#preset').select_option('us'); page.locator('#run').click(); assert 'Tabloid' in page.locator('#plans').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth')<=390
    assert not errors and not http,(errors,http)
    browser.close()
print('PASS: Chromium sample, selection, CSV download, stale result, invalid input, reset, US preset, 390px, no errors/network')
