from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#verdict').inner_text().startswith('第3点は許容差外')
    assert page.locator('#rows tr').count()==5
    page.locator('#p3').fill('24.96');assert page.locator('#results').is_hidden()
    page.get_by_role('button',name='校正・検算').click();assert page.locator('#verdict').inner_text().startswith('第3点は許容差内')
    with page.expect_download() as dl:page.locator('#download').click()
    data=json.loads(dl.value.path().read_text());assert data['pass'] is True and len(data['rows'])==5
    page.locator('#targets').fill('10 30 50');page.get_by_role('button',name='校正・検算').click();assert page.locator('#rows tr').count()==3 and '外挿' in page.locator('#rows tr').first.inner_text()
    page.locator('#a2').fill('21');page.get_by_role('button',name='校正・検算').click();assert page.locator('#results').is_hidden() and '5°' in page.locator('#error').inner_text()
    page.locator('#reset').click();assert page.locator('#rows tr').count()==5
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: initial/updated verdict, invalidation, download, extrapolation, invalid input, reset, mobile layout, no external HTTP or JS errors: PASS')
