from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#repair').inner_text()=='F2'
    assert page.locator('#diff').inner_text()=='20'
    assert page.locator('#netA .sticker').count()==54
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#stepA').fill('0')
    assert page.locator('#stepTextA').inner_text()=='0/4 · Start'
    assert page.locator('#repair').inner_text()=='F2'
    with page.expect_download() as d: page.locator('#save').click()
    j=json.loads(Path(d.value.path()).read_text());assert j['repair']=='F2' and j['shortestProven'] and j['differences']['identity']==20
    page.locator('#apply').click();assert page.locator('#diff').inner_text()=='0'
    page.locator('#a').fill('R U');assert not page.locator('#output').is_visible()
    page.locator('#inverse').click();assert page.locator('#b').input_value()=="U' R'"
    page.locator('#mirror').click();assert page.locator('#b').input_value()=="L' U'"
    page.locator('#a').fill('Rw');page.locator('#run').click();assert not page.locator('#output').is_visible() and 'Unsupported' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#repair').inner_text()=='F2'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: set_content, sample, 54 stickers, slider, JSON download, apply, invalidation, inverse, mirror, invalid notation, reset, 390px layout; 0 JS errors / HTTP(S) requests')
