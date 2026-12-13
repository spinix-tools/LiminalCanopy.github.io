from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert 'あと 1 人' in page.locator('#status').inner_text()
    assert page.locator('.chain').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text());assert data['minimum']==3 and data['peak']==2
    page.fill('#travel','場所,袖L,袖R\n袖L,0,0\n袖R,0,0')
    assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('.chain').count()==2
    page.fill('#tasks','broken');page.click('#run');assert page.locator('#save').is_disabled();assert page.locator('.chain').count()==0
    page.click('#reset');assert page.locator('.chain').count()==3
    page.fill('#tasks','<img src=x onerror=alert(1)>,0,1,袖L');page.click('#run');assert page.locator('#result img').count()==0
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, JSON, zero travel, invalid input, reset, inert HTML, mobile, no external HTTP/JS errors: PASS')
