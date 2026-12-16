from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '指定した条件で成立' in page.locator('#summary').inner_text()
    assert '1.78 pt' in page.locator('#summary').inner_text()
    page.screenshot(path=str(Path(__file__).with_name('desktop.png')),full_page=True)
    page.locator('#tolerance').fill('1');assert page.locator('#output').is_hidden()
    page.locator('#run').click();assert '許容誤差を超過' in page.locator('#summary').inner_text()
    page.locator('#impossible').click();assert '配合なし' in page.locator('#summary').inner_text()
    page.locator('#beans').fill('50,0,88,400\n50,80,90,300');page.locator('#run').click();assert page.locator('#output').is_hidden()
    page.locator('#reset').click();assert '1.78 pt' in page.locator('#summary').inner_text()
    with page.expect_download() as d:page.locator('#download').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['g']==[240,160,100] and data['passes']
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(Path(__file__).with_name('mobile.png')),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Browser PASS: initial, stale invalidation, tolerance failure, stock failure, invalid data, reset, JSON, 390px, no HTTP or JS errors')
    b.close()
