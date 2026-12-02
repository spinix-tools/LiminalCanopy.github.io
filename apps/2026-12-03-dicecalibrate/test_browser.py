from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':960},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert '13.75 → 1.11' in page.locator('#output').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    result=json.loads(Path(d.value.path()).read_text()); assert result['faces']==[1,5,7,4,5,6]
    page.locator('#apply').click(); assert page.locator('#base').input_value()=='1,5,7,4,5,6'; assert '0 / 6' in page.locator('#output').inner_text()
    page.locator('#base').fill('bad'); assert page.locator('#save').is_disabled(); page.locator('button[type=submit]').click(); assert page.locator('#error').inner_text()
    page.locator('#sample').click(); assert page.locator('#error').inner_text()==''; assert page.locator('#save').is_enabled()
    page.locator('#locks').fill(''); page.locator('button[type=submit]').click(); assert '5,005' in page.locator('#output').inner_text()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors; assert not requests,requests
    browser.close()
print('Chromium: initial metrics, JSON download, apply, invalidation, invalid input, reset, 5005 candidates, mobile overflow, no errors or requests passed')
