from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#total').inner_text()=='4' and page.locator('#cost').inner_text()=='1' and page.locator('#count').inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#pick','1');assert 'VMMM' in page.locator('#pick').inner_text()
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']=='VMMM' and data['r']['cost']==1
    page.click('#apply');assert page.locator('#cost').inner_text()=='0'
    page.fill('#src','50 M!\n80 M!\n130 ?\n100 M');assert page.locator('#result').is_hidden();page.click('#run');assert page.locator('#total').inner_text()=='0' and page.locator('#apply').is_disabled()
    page.fill('#src','90 M');page.click('#run');assert page.locator('#result').is_hidden()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium UI, download, apply, invalidation, lock, invalid input, mobile, no HTTP or JS error: PASS')
