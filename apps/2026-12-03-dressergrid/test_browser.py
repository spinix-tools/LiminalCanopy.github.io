from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert '配置可能' in page.locator('#status').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#staff').fill('1');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '人数不足' in page.locator('#status').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['minimum']==2 and data['staff']==1
    page.locator('#jobs').fill('X,0,10,9');page.locator('#run').click();assert '単独でも' in page.locator('#status').inner_text()
    page.locator('#jobs').fill('X,0,10,0');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    b.close()
print('Chromium HTML, sample, shortage, invalidation, JSON download, impossible, invalid, mobile, zero external requests/errors: passed')
