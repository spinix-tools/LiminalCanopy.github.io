from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric').inner_text()=='アフィン'
    assert 'アフィン' in page.locator('#length').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.click('#simple'); assert page.locator('.metric').inner_text()=='等方＋回転'
    page.fill('#tol','0'); assert page.locator('#save').is_disabled()
    page.click('#run'); assert page.locator('.metric').inner_text()=='等方＋回転'
    page.fill('#segment','0,0,100,0'); page.click('#measure'); assert '50 µm' in page.locator('#length').inner_text()
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text()); assert data['choice']==0 and data['measured']['lengths'][0]==50
    page.fill('#check','0,0,5,-3'); page.click('#run'); assert '重複' in page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#demo'); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: samples, invalidation, segment, JSON download, duplicate rejection, 390px, zero JS errors/HTTP requests passed')
