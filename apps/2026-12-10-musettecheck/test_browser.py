from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4 / 6' in page.locator('#out').inner_text()
    assert '1.000 – 1.000 または 5.000 – 5.000' in page.locator('#out').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#v50').fill('2'); page.locator('#v51').fill('2')
    assert page.locator('#save').is_disabled()
    page.get_by_role('button',name='監査する').click()
    assert '0 / 6' in page.locator('#out').inner_text()
    page.locator('#v50').fill('1');page.locator('#v51').fill('1');page.get_by_role('button',name='監査する').click()
    assert '2 / 6' in page.locator('#out').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    assert len(json.loads(Path(d.value.path()).read_text())['models'])==2
    page.locator('#v50').fill('abc');page.get_by_role('button',name='監査する').click();assert page.locator('#save').is_disabled()
    page.locator('#reset').click();assert '4 / 6' in page.locator('#out').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: browser initial, contradiction, narrowing, download, invalidation, invalid input, reset, mobile, no JS errors / HTTP requests')
