from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#baseN').inner_text()=='3'
    assert page.locator('#bestN').inner_text()=='0'
    assert page.locator('#zeroN').inner_text()=='2'
    page.get_by_role('button',name='503.000',exact=True).click()
    assert '新規 3 / 解消 3 / 継続 0' in page.locator('#summary').inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    report=json.loads(Path(d.value.path()).read_text());assert len(report['rows'])==5
    page.locator('#freq').fill('bad');assert not page.locator('#results').is_visible()
    page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#reset').click();assert page.locator('#results').is_visible()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium set_content, candidate selection, download, invalidation, reset, 390px, no external HTTP or page errors: PASS')
