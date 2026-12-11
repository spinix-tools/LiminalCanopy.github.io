from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#metrics .winner').count()==2
    assert page.locator('#grid .cell').count()==12
    assert page.locator('#grid .slower').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text())
    assert abs(data['crossover']-1.7)<1e-9
    page.fill('#press','3');assert page.locator('#result').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run');assert page.locator('#metrics .winner').count()==1
    assert '逐次' in page.locator('#metrics .winner').inner_text()
    page.select_option('#mode','linear');assert page.locator('#grid .slower').count()==0
    page.fill('#weights','1,2\n3');page.click('#run');assert page.locator('#status').get_attribute('class')=='error'
    page.click('#reset');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.fill('#weights','\n'.join([' '.join(['1']*12)]*12));page.click('#run')
    assert page.locator('#grid .cell').count()==144
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium inline HTML, calculation, mode change, invalidation, invalid input, JSON download, 390px (12 and 144 cells), 0 JS errors/HTTP requests')
