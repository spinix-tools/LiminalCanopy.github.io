from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#good').inner_text()=='3'
    assert page.locator('#bad').inner_text()=='2'
    assert page.locator('#maybe').inner_text()=='1'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#omit','shared')
    assert page.locator('#good').inner_text()=='1'
    assert page.locator('#bad').inner_text()=='4'
    page.select_option('#filter','lost')
    assert page.locator('#rows tr').count()==2
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text())
    assert len(data['results'])==6 and data['omit']=='shared'
    assert sum(r['lost']!='-' for r in data['results'])==2
    page.fill('#assets','bad Z');assert not page.locator('#report').is_visible()
    page.click('#run');assert '不正' in page.locator('#message').inner_text()
    page.click('#sample');assert page.locator('#good').inner_text()=='3'
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close()
print('PASS: Chromium set_content, sample, removal, filter, JSON download, invalidation, invalid input, reset, 390px, no errors or HTTP requests')
