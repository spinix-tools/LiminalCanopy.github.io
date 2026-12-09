from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.entry').count()==3
    assert page.locator('.metric').all_text_contents()==['1','1','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert [r['status'] for r in data['rows']]==['positive','overlap','negative']
    page.locator('#events').fill('M,0,10,0\nW,1,100,2,0\nM,2,2,0')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('.metric').all_text_contents()==['0','0','1']
    page.locator('#events').fill('M,0,10,0\nW,1,101,2,0\nM,2,2,0')
    page.locator('#run').click()
    assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: initial results, JSON download, edits, invalid input, reset, 390px, no JS errors or external HTTP requests')
