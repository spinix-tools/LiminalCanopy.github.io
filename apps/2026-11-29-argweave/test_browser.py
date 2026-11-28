from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '3件' in page.locator('#status').inner_text()
    page.locator('#rewrite').click(); assert page.locator('#candidate').inner_text()=='重量 %3$.*2$f kg（%1$s）'
    assert page.locator('#apply').is_enabled()
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['proposal']['report']['pass']
    page.locator('#apply').click(); assert '契約一致' in page.locator('#status').inner_text()
    page.locator('#dst').fill('%n'); assert page.locator('#save').is_disabled() and page.locator('#apply').is_disabled()
    page.locator('#sample').click();page.locator('#rewrite').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#mapping').fill('1,2,3');assert page.locator('#apply').is_disabled();page.locator('#rewrite').click();assert page.locator('#apply').is_disabled()
    page.locator('#src').fill('<img src=x onerror=alert(1)> %s');page.locator('#dst').fill('<script>throw 1</script> %s');assert '契約一致' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});page.locator('#rewrite').click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: initial, rewrite, download, apply, invalid, stale, text input, mobile, errors/network passed')
