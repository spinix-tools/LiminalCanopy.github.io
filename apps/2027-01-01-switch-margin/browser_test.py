from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, tempfile
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text(encoding='utf-8'))
    assert page.locator('#count').inner_text()=='3 / 3'
    assert page.locator('#cap').inner_text()=='±9 ms'
    assert page.locator('#verdict').inner_text()=='成立'
    page.locator('#jitter').fill('10')
    assert page.locator('#result').is_hidden() and page.locator('#export').is_disabled()
    page.locator('#run').click(); assert page.locator('#verdict').inner_text()=='要修正'
    page.locator('#demo').click(); page.locator('#mode').select_option('held'); page.locator('#run').click()
    assert page.locator('#cap').inner_text()=='0 msでも不可'
    page.locator('#notes').fill('invalid');page.locator('#run').click();assert page.locator('#result').is_hidden()
    page.locator('#demo').click()
    with page.expect_download() as d: page.locator('#export').click()
    with tempfile.TemporaryDirectory() as t:
        path=Path(t)/'plan.csv'; d.value.save_as(path)
        rows=list(csv.DictReader(path.open(encoding='utf-8-sig')))
        assert len(rows)==3 and rows[1]['proposed_ms']=='220' and rows[1]['feasible']=='true'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not remote,(errors,remote)
    browser.close()
print('Chromium: sample, invalidation, jitter boundary, held mode, invalid input, reset, CSV, mobile overflow, JS errors and HTTP requests passed')
