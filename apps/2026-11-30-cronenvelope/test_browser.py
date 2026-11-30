from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert '240 → 0' in page.locator('#stats').inner_text()
    assert page.locator('#rows tr').count()==24
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['better']==240 and len(data['changes'])==24
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#jobs').fill('bad');assert page.locator('#result').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#jobs').fill('<img src=x onerror=alert(1)>|1|2|0 * * * *|');page.locator('#run').click();assert page.locator('#result').is_visible() and page.locator('img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not [r for r in requests if r.startswith(('http:','https:'))]
    browser.close()
print('browser: sample, JSON download, invalidation, invalid input, HTML data, mobile, no JS errors/HTTP requests: pass')
