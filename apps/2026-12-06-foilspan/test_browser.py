from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#covered').inner_text()=='4 / 4'
    assert page.locator('#count').inner_text()=='3'
    assert page.locator('#margin').inner_text()=='0.05'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['chosen']==[550,640,790]
    page.locator('#widths').fill('5.5');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert page.locator('#covered').inner_text()=='2 / 4'
    page.locator('#widths').fill('bad');page.locator('#run').click();assert page.locator('#result').is_hidden()
    page.locator('#reset').click();assert page.locator('#covered').inner_text()=='4 / 4'
    page.locator('#groups').fill('<img src=x onerror=alert(1)>\t3\t3\t0\t0.8\t1.6');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium sample, download, partial/invalid, reset, escaped text, mobile, 0 HTTP, 0 JS errors')
