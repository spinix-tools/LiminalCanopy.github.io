from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    print('sample',page.locator('#count').inner_text(),page.locator('#minimum').inner_text(),page.locator('#straight').inner_text())
    assert page.locator('#count').inner_text()=='30'
    assert page.locator('#minimum').inner_text()=='2'
    assert page.locator('#straight').inner_text()=='6'
    page.click('#next'); assert '経路 1/2' in page.locator('#status').inner_text()
    page.click('#all'); page.click('#clear'); assert page.locator('#minimum').inner_text()=='0'
    page.locator('[data-edge="0-1"]').click();page.locator('[data-edge="1-7"]').click()
    assert page.locator('#minimum').inner_text()=='1' and page.locator('#straight').inner_text()=='2'
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['minimum']==1 and len(data['edges'])==2
    page.click('#sample');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(Path(__file__).with_name('mobile.png')),full_page=True)
    page.set_viewport_size({'width':1100,'height':900});page.screenshot(path=str(Path(__file__).with_name('desktop.png')),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close();print('Browser interaction, download, mobile width, zero JS errors/HTTP requests passed')
