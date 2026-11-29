from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    expected='到着先 %2$s、出発地 %1$s：%5$*3$.*4$f USD (100%%)'
    assert page.locator('#output').inner_text()==expected
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    assert Path(d.value.path()).read_text()==expected
    page.locator('#mapping select').nth(0).select_option('0')
    assert page.locator('#save').is_disabled()
    page.locator('#build').click();assert '1対1' in page.locator('#status').inner_text()
    page.locator('#dst').fill('%n');assert page.locator('#build').is_disabled()
    page.locator('#parse').click();assert '未対応' in page.locator('#status').inner_text()
    page.locator('#src').fill('%s');page.locator('#dst').fill('<img src="https://example.com/a"> %s');page.locator('#parse').click();page.locator('#mapping select').select_option('0');page.locator('#build').click();assert page.locator('#output img').count()==0
    page.locator('#example').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Browser: sample, download, invalid mapping, invalid format, invalidation, text safety, 390px layout, no errors/HTTP: passed')
