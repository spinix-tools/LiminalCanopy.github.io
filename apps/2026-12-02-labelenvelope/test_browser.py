from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '配置可能' in page.locator('#status').inner_text()
    assert '3 / 4' in page.locator('#metrics').inner_text()
    assert '4 / 4' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as download: page.locator('#save').click()
    data=json.loads(Path(download.value.path()).read_text());assert data['after']==4 and data['x']['shift']==-10
    page.locator('#cw').fill('38');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '配置不可' in page.locator('#status').inner_text()
    page.locator('#samples').fill('<img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click();assert '配置可能' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    b.close()
print('PASS: HTML via set_content, sample, actual JSON, stale result, infeasible, invalid input, reset, mobile, no external requests or JS errors')
