from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[];net=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:net.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((p/'index.html').read_text());assert '3/4' in page.locator('#stats').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['matched']==3 and data['baseline']==2
    page.locator('#lo').fill('200');assert page.locator('#save').is_disabled();page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert '3/4' in page.locator('#stats').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not net,(errors,net)
    b.close()
print('PASS: HTML set_content, sample, JSON download, invalidation, validation, reset, mobile width, zero page errors / HTTP requests')
