from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#peak').inner_text()=='60 mm'
    assert page.locator('#touch').inner_text()=='5 回'
    assert '20 mm' in page.locator('#verdict').inner_text()
    page.locator('#next').click(); assert page.locator('#step').inner_text().startswith('1 / 5')
    page.locator('#prev').click(); assert page.locator('#step').inner_text().startswith('0 / 5')
    page.locator('#limit').fill('60'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '実行可能' in page.locator('#verdict').inner_text()
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['plan']['peak']==60 and len(data['plan']['path'])==5
    page.locator('#blocks').fill('x,101,1,2'); page.locator('#run').click(); assert page.locator('#result').is_hidden() and '容量超過' in page.locator('#status').inner_text()
    page.locator('#blocks').fill('<img src=x onerror=alert(1)>,10,1,2'); page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#reset').click(); page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium UI, download, invalidation, overflow, safe rendering, no JS errors/HTTP: PASS')
