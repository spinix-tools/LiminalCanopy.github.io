from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['101','30','30']
    assert page.locator('#witness').inner_text().endswith('0')
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['changed']==30 and data['stats'][1][1]['blocked']==30
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#copy').click();assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#stats strong').all_text_contents()==['101','0','0']
    page.locator('#next').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: sample, copy, invalid input, JSON download, 390px layout, no HTTP or page errors: PASS')
