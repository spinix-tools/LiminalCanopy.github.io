from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':950},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==6
    assert page.locator('#after .conflict').count()==0
    assert page.locator('#stats b').all_text_contents()==['3','24','16','0']
    with page.expect_download() as d: page.locator('#download').click()
    assert 'Wash_B,17,25,40,16,0,8' in Path(d.value.path()).read_text()
    page.locator('#reserve').fill('1-512'); assert not page.locator('#result').is_visible()
    page.locator('#run').click(); assert 'No feasible' in page.locator('#status').inner_text()
    page.locator('#fixtures').fill('bad');page.locator('#run').click();assert 'Invalid row' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#result').is_visible()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: direct HTML load, sample, CSV download, infeasible and invalid input, reset, mobile width; 0 JS errors / HTTP requests')
