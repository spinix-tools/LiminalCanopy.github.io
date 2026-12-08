from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#metrics').inner_text().find('68.74%')>=0
    assert page.locator('#policy tr').first.inner_text().endswith('温存')
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.select_option('#stage','1'); assert '3d6' in page.locator('#detail').inner_text()
    page.fill('#remaining','101'); assert page.locator('#save').is_disabled()
    page.fill('#remaining','3'); assert page.locator('#save').is_enabled()
    with page.expect_download() as d: page.click('#save')
    payload=json.loads(Path(d.value.path()).read_text())
    assert payload['state']=={'i':1,'b':1,'g':3} and len(payload['policy'])==4
    page.fill('#budget','0'); assert page.locator('#result').is_hidden()
    page.click('#run'); assert '39.81%' in page.locator('#metrics').inner_text()
    page.fill('#stages','<img src=x onerror=alert(1)>'); page.click('#run')
    assert page.locator('#result').is_hidden() and page.locator('#error').inner_text()
    page.click('#reset'); assert '68.74%' in page.locator('#metrics').inner_text()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML set_content, sample, policy, invalid state, JSON download, stale result, invalid input, reset, 390px layout; no JS errors or HTTP requests.')
