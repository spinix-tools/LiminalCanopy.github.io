from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['7/7','5/7','2','0']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','regression'); assert page.locator('#rows tr').count()==2
    page.locator('#suggestions button').first.click(); assert page.locator('#stats strong').all_text_contents()==['7/7','6/7','1','0']
    page.locator('#suggestions button').first.click(); assert page.locator('#stats strong').all_text_contents()==['7/7','7/7','0','0']
    with page.expect_download() as dl: page.click('#save')
    data=json.loads(Path(dl.value.path()).read_text()); assert data['summary']['passB']==7
    page.fill('#after','[bad'); assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run'); assert '語句' in page.locator('#status').inner_text() and page.locator('#results').is_hidden()
    page.click('#sample'); assert page.locator('#stats strong').all_text_contents()==['7/7','5/7','2','0']
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML direct load, filter, 2 repairs, JSON download, invalidation, invalid input, reset, 390px, 0 JS errors / HTTP requests')
