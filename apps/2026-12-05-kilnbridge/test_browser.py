from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '13 組' in page.locator('#stats').inner_text()
    assert 'R1、R3、R5' in page.locator('#plan').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#cap').fill('4');assert '13 → 0' in page.locator('#plan').inner_text()
    with page.expect_download() as event: page.locator('#export').click()
    data=json.loads(Path(event.value.path()).read_text());assert data['remaining']==0 and data['plannedNotObserved'] and data['proposedRecipes']==['R1','R3','R5','R6']
    page.locator('#cap').fill('0');assert page.locator('#export').is_disabled()
    page.locator('#cap').fill('3');page.get_by_label('R6 B3',exact=True).check();assert '未試験：なし' in page.locator('#groups').inner_text()
    page.locator('#nr').fill('12');page.locator('#nb').fill('12');page.locator('#resize').click();assert page.locator('#matrix input').count()==144
    page.locator('#reset').click();assert page.locator('#matrix input').count()==18
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium interaction, JSON download, invalid capacity, checkbox, resize/reset, mobile, 0 JS errors / HTTP requests')
