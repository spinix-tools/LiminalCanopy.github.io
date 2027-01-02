from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '全4群成立' in page.locator('#summary').inner_text()
    assert '第2群で行き詰まり' in page.locator('#summary').inner_text()
    assert page.locator('tbody tr').count()==4
    with page.expect_download() as dl: page.click('#save')
    assert len(Path(dl.value.path()).read_text().splitlines())==5
    page.fill('#events','0 | 127'); assert page.locator('#save').is_disabled()
    page.click('#run'); assert '成立しません' in page.locator('#summary').inner_text()
    page.fill('#events','oops'); page.click('#run'); assert '入力エラー' in page.locator('#summary').inner_text()
    page.click('#reset'); assert '全4群成立' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium checks passed: sample, greedy, table, CSV, invalidation, infeasible, invalid, reset, width, no errors/network')
