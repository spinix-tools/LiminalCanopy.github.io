from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#compare tr').count()==4
    assert page.locator('#detail tr').count()==9
    assert '1回' in page.locator('#stats').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['selected']=='flex' and data['plans'][2]['shortTurns']==1
    page.locator('#mode').select_option('right')
    assert page.locator('#output').is_hidden()
    page.locator('#run').click()
    assert '3回' in page.locator('#stats').inner_text()
    page.locator('#seq').fill('999,0')
    page.locator('#run').click()
    assert page.locator('#output').is_hidden() and page.locator('#error').inner_text()
    page.locator('#sample').click()
    assert page.locator('#output').is_visible()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: comparison, mode change, stale result invalidation, invalid input, reset, JSON download, mobile width, no JS exceptions or HTTP(S) requests passed.')
