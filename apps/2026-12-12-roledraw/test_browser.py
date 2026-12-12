from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#actual').inner_text()=='57.171%'
    assert page.locator('#delta').inner_text()=='14.622 pt'
    assert page.locator('.tile').count()==7
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#swaps button').first.click()
    assert page.locator('#c').input_value()=='9'
    assert page.locator('#actual').inner_text()=='61.568%'
    with page.expect_download() as dl:
        page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text()); assert data['baseline']['counts']==[4,4,9,43]
    page.locator('#h').fill('0'); assert not page.locator('#out').is_visible()
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#actual').inner_text()=='57.171%'
    page.locator('#gate').check(); page.locator('#run').click(); assert page.locator('#actual').inner_text()!='57.171%'
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, witness, apply, JSON download, stale-result clearing, invalid input, reset, conditional calculation, 390px width passed; 0 JS errors / 0 external HTTP requests')
