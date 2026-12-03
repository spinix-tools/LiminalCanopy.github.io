from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); assert page.locator('.stat strong').all_text_contents()==['8区間','2区間']
    with page.expect_download() as d: page.locator('#save').click()
    result=json.loads(Path(d.value.path()).read_text()); assert result['best']['starts']==2 and len(result['best']['order'])==8
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#limit').fill('0'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert page.locator('.stat strong').all_text_contents()==['8区間','8区間']
    page.locator('#clear').click();page.locator('#run').click();assert '1〜14目' in page.locator('#status').inner_text()
    for i in range(15):page.locator('.cell').nth(i).click()
    assert page.locator('#count').inner_text()=='14 / 14目';assert '最大14目' in page.locator('#status').inner_text()
    page.locator('#run').click(); assert page.locator('#save').is_enabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content: sample, JSON download, limit, clear, validation, 14 cells, mobile overflow; no JS errors or HTTP requests')
