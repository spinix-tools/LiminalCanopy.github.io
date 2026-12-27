from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.window').count()==2
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['common']==5 and len(data['windows'])==2
    page.locator('#a').fill('A\nA');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '重複' in page.locator('#out').inner_text()
    page.locator('#a').fill('A\nB');page.locator('#b').fill('A\nB');page.locator('#run').click();assert '矛盾' in page.locator('#out').inner_text()
    page.locator('#reverse').uncheck();page.locator('#run').click();assert '一致' in page.locator('#out').inner_text()
    page.locator('#a').fill('<img src=x onerror=alert(1)>\nB');page.locator('#run').click();assert page.locator('#out img').count()==0
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.locator('#clear').click();assert page.locator('#save').is_disabled();assert not errors and not requests
    print('Browser UI, JSON, validation, order conflict, direction, safe rendering, mobile width, clear, no page errors or HTTP(S): passed')
    b.close()
