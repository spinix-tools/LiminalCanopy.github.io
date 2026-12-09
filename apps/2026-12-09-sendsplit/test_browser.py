from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1050},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#verdict').inner_text()=='指定条件内で全枠を配分できます。'
    assert page.locator('.group').count()==2
    with page.expect_download() as d: page.locator('#save').click()
    result=json.loads(Path(d.value.path()).read_text());assert [g['send'] for g in result['groups']]==[95,120]
    page.locator('#limit').fill('1');assert not page.locator('#results').is_visible();page.locator('#run').click();assert '不成立' in page.locator('#verdict').inner_text()
    page.locator('#times').fill('70,100');page.locator('#run').click();assert '単独でも不成立：1' in page.locator('#verdict').inner_text()
    page.locator('#times').fill('70,xxx');page.locator('#run').click();assert not page.locator('#results').is_visible();assert '整数' in page.locator('#message').inner_text()
    page.locator('#reset').click();assert page.locator('.group').count()==2
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium input, grouping, impossible, reset, JSON download, 390px; no JS errors or HTTP requests')
