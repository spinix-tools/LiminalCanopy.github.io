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
    assert 'アフィン' in page.locator('#results').inner_text()
    assert page.locator('#printCorrect').is_enabled()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d:
        page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text());assert report['best']=='アフィン' and len(report['correction'])==6
    page.evaluate('window.print=()=>{window.printCalled=true}')
    page.locator('#printTest').click();assert page.locator('#printArea svg').count()==2
    assert page.evaluate('window.printCalled')
    plain=page.locator('#printArea svg').nth(1).inner_html()
    page.locator('#printCorrect').click();assert page.locator('#printArea svg').nth(1).inner_html()!=plain
    page.emulate_media(media='print');assert page.locator('#printArea').is_visible() and not page.locator('main').is_visible();page.emulate_media(media='screen')
    page.locator('#v40').fill('15');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '補正見送り' in page.locator('#results').inner_text();assert page.locator('#printCorrect').is_disabled()
    page.locator('#clear').click();page.locator('#run').click();assert '測定値5点' in page.locator('#message').inner_text()
    page.locator('#flip').select_option('y');page.locator('#example').click();assert page.locator('#printCorrect').is_enabled()
    page.locator('#paper').select_option('215.9,279.4');assert page.locator('#v00').input_value()=='';page.locator('#example').click()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: HTML DOM, sample, JSON, print DOM, media, holdout, invalidation, invalid input, paper/flip, mobile; JS errors=0 HTTP requests=0')
    browser.close()
