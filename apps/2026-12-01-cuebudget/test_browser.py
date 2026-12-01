from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '1350 ms' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    assert '00:00:01,850 --> 00:00:04,350' in d.value.path().read_text()
    with page.expect_download() as d: page.click('#report')
    assert json.loads(d.value.path().read_text())['movement']==1350
    page.fill('#budget','1000'); assert page.locator('#save').is_disabled()
    page.click('#run'); assert '許容超過' in page.locator('#status').inner_text() and page.locator('#save').is_disabled()
    page.fill('#locks','1'); page.click('#run'); assert '成立不能' in page.locator('#status').inner_text()
    page.click('#sample'); page.fill('#cuts','1000'); page.click('#run'); assert 'またいで' in page.locator('#status').inner_text()
    page.click('#sample'); page.click('#run'); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: HTML loaded via set_content, sample, SRT/JSON downloads, budget block, locked cue failure, cut validation, stale result, mobile width, zero JS errors and HTTP requests')
