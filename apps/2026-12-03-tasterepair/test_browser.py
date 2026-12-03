from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#base').inner_text()=='60.00'
    assert page.locator('#score').inner_text()=='14.00'
    assert page.locator('#orders tr').count()==9
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#csv')
    csv=Path(d.value.path()).read_text().splitlines(); assert len(csv)==6 and csv[1].startswith('4,') and len(csv[1].split(','))==5
    with page.expect_download() as d: page.click('#json')
    report=json.loads(Path(d.value.path()).read_text()); assert report['past']==[[0,1,2,3]]*3 and report['score']==14
    page.fill('#past','AABC'); assert not page.locator('#out').is_visible(); page.click('#run'); assert '1行目' in page.locator('#status').inner_text()
    page.click('#reset'); assert page.locator('#score').inner_text()=='14.00'
    page.fill('#total','3'); page.click('#run'); assert page.locator('#remaining').inner_text()=='0'
    page.click('#reset'); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: HTML set_content, sample, CSV/JSON download, invalid input, stale invalidation, reset, zero remaining, 390px, no JS errors or external requests.')
