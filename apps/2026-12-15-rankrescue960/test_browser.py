from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#exact').inner_text()=='0'
    assert page.locator('#distance').inner_text()=='1'
    print('sample candidates:',page.locator('#candidate option').count(),page.locator('#repairs').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#clear'); assert page.locator('#exact').inner_text()=='960'
    page.click('#random'); assert len(page.locator('#board .sq').all())==64
    page.click('#apply'); assert page.locator('#exact').inner_text()=='1'
    page.click('#standard'); assert '#518' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.click('#save')
    assert Path(d.value.path()).read_text().strip()==page.locator('#fen').inner_text()
    page.click('#sample')
    with page.expect_download() as d: page.click('#csv')
    lines=Path(d.value.path()).read_text().splitlines(); assert len(lines)==page.locator('#candidate option').count()+1
    page.locator('#locks select').nth(0).select_option('?'); assert int(page.locator('#exact').inner_text())>0
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser input, sample, clear, random, apply, FEN/CSV download, mobile overflow; zero JS errors and HTTP requests PASS')
