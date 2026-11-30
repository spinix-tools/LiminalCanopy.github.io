from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#min').inner_text()=='4' and page.locator('#max').inner_text()=='5'
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    j=json.loads(d.value.path().read_text()); assert j['min']==4 and j['max']==5
    page.locator('#input').fill('x\told\t?'); assert page.locator('#result').is_hidden();page.locator('#run').click();assert 'Missing candidate' in page.locator('#status').inner_text()
    page.locator('#input').fill('x\t<img src=x onerror=alert(1)>\tA');page.locator('#run').click();assert page.locator('#rows img').count()==0 and page.locator('#min').inner_text()=='1'
    page.locator('#clear').click();assert page.locator('#result').is_hidden() and page.locator('#input').input_value()==''
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    b.close()
print('PASS: Chromium inline HTML, sample, JSON download, stale result, unknown, escaped HTML, clear, 390px, 0 HTTP requests / JS errors')
