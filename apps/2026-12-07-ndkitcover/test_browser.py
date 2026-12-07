from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.metric b').all_text_contents()==['3/4','2枚','4/4']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['kit']==[0,2] and data['covered']==3
    page.locator('#budget').fill('0'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert page.locator('.metric b').first.inner_text()=='0/4'
    page.locator('#scenes').fill('x,1/0,2');page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#reset').click();assert page.locator('.metric b').first.inner_text()=='3/4'
    page.locator('#filters').fill('<img src=x onerror=alert(1)>,3');page.locator('#scenes').fill('test,1,8');page.locator('#run').click();assert page.locator('.pill').inner_text().startswith('<img');assert page.locator('img').count()==0
    page.locator('#reset').click();page.screenshot(path=str(Path(__file__).with_name('mobile.png')),full_page=True)
    page.set_viewport_size({'width':1100,'height':900});page.screenshot(path=str(Path(__file__).with_name('desktop.png')),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close(); print('Chromium set_content: sample, download, zero budget, invalid input, reset, HTML escaping, responsive width, no errors or external HTTP passed.')
