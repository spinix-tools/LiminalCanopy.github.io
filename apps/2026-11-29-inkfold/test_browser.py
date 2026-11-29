from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1050},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); assert page.locator('#output').is_visible()
    assert '11,200' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#download')
    data=json.loads(Path(d.value.path()).read_text()); assert data['plan']['cost']==11200 and data['baseline']['cost']==14000
    page.fill('#pages','5'); assert not page.locator('#output').is_visible()
    page.fill('#colors',''); page.click('#run'); assert 'ありません' in page.locator('#status').inner_text()
    page.fill('#blanks','3'); page.click('#run'); assert page.locator('#output').is_visible()
    page.fill('#colors','99'); page.click('#run'); assert not page.locator('#output').is_visible()
    page.click('#reset'); assert '11,200' in page.locator('#metrics').inner_text()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium inline HTML, sample, download, invalidation, infeasible, invalid, reset, mobile, no external requests passed')
