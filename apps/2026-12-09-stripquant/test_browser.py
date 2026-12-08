from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#best').inner_text()=='0.162 EV'
    assert page.locator('#rows tr').count()==7
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#csv').click()
    csv=Path(d.value.path()).read_text(); assert len(csv.splitlines())==8 and csv.splitlines()[1].startswith('1,2.700000,3.000000')
    page.locator('#budget').fill('1'); assert page.locator('#out').is_hidden()
    page.locator('button[type=submit]').click(); assert 'Infeasible' in page.locator('#status').inner_text()
    page.locator('button[type=reset]').click(); page.locator('#out').wait_for(state='visible'); assert page.locator('#best').inner_text()=='0.162 EV'
    page.locator('#low').fill('0.3');page.locator('button[type=submit]').click();assert 'Invalid input' in page.locator('#status').inner_text()
    page.locator('button[type=reset]').click();page.locator('#out').wait_for(state='visible')
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium direct HTML load, edit, invalid/infeasible, reset, CSV, 390px, no JS errors or HTTP requests: PASS')
