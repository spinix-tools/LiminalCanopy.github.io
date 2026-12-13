from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#verdict').inner_text()=='DF のみと両立'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as download:
        page.locator('#save').click()
    assert json.loads(Path(download.value.path()).read_text())['possible']==['DF']
    page.locator('#data').fill('00:01:00:00,0')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('#verdict').inner_text()=='NDF のみと両立'
    page.locator('#data').fill('00:10:00:00,0')
    page.locator('#run').click()
    assert '識別不能' in page.locator('#verdict').inner_text()
    page.locator('#data').fill('00:00:00:00,0\n00:00:00:00,1')
    page.locator('#run').click()
    assert '両方式とも不整合' in page.locator('#verdict').inner_text()
    page.locator('#rate').select_option('60')
    page.locator('#data').fill('00:00:59:59,0\n00:01:00:04,1')
    page.locator('#run').click()
    assert page.locator('#verdict').inner_text()=='DF のみと両立'
    page.locator('#data').fill('<script>alert(1)</script>')
    page.locator('#run').click()
    assert page.locator('#verdict').inner_text()=='入力エラー' and page.locator('#save').is_disabled()
    page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, JSON download, all four verdicts, 59.94, invalidation, invalid input, mobile width; no page errors or HTTP requests')
    b.close()
