from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '5 枠' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#overlap').fill('0')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert '4 枠' in page.locator('#status').inner_text()
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text());assert data['plan']['count']==4 and data['input']['overlap']==0
    page.locator('#motifs').fill('0,10');page.locator('#run').click();assert '成立不能' in page.locator('#status').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#motifs').fill('x,10');page.locator('#run').click();assert '座標' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert '5 枠' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML content, sample, changed settings, stale state, JSON download, infeasible/invalid, reset, 390px, no JS errors or HTTP requests')
