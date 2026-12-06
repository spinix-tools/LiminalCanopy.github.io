from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#source').fill('12月 12人 123 <img src=x onerror=alert(1)> 😀')
    page.locator('#rows select').nth(1).select_option('plain')
    assert '12' in page.locator('#groups').inner_text()
    page.locator('#filter').select_option('mixed')
    assert page.locator('#rows tr').count()==2
    assert page.locator('#pb img').count()==0
    with page.expect_download() as d: page.locator('#html').click()
    out=Path(d.value.path()).read_text(); assert '&lt;img' in out and out.count('<span class="tcy">12</span>')==1
    with page.expect_download() as d: page.locator('#json').click()
    j=json.loads(Path(d.value.path()).read_text());assert j['mixed']==['12'] and j['counts']['diff']==2
    page.locator('#source').fill('a '*1501);assert page.locator('#html').is_disabled();assert '1,500' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#html').is_enabled()
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors;assert not [r for r in requests if r.startswith(('http:','https:'))],requests
    browser.close()
print('PASS: Chromium UI, override/filter, HTML escaping, two downloads, limit/reset, mobile, no JS errors or HTTP requests')
