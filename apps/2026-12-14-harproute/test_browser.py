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
    assert page.locator('#metrics b').all_text_contents()==['6','8','2']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['cost']==6
    page.fill('#melody','C#4');assert page.locator('#save').is_disabled();page.click('#run');assert '演奏候補' in page.locator('#status').inner_text()
    page.select_option('#mode','custom');page.fill('#allowed',"-1'");page.click('#run');assert page.locator('#metrics b').first.inner_text()=='3'
    page.fill('#melody','C4 C4');page.fill('#cap','1');page.click('#run');assert '上限' in page.locator('#status').inner_text()
    page.fill('#melody','C4 | C4');page.click('#run');assert page.locator('#metrics b').first.inner_text()=='0'
    page.fill('#travel','');page.click('#run');assert '空欄' in page.locator('#status').inner_text()
    page.click('#reset');assert page.locator('#metrics b').all_text_contents()==['6','8','2']
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, JSON download, invalidation, custom bend, cap/rest, empty input, reset, 390px, 0 JS errors/HTTP requests')
