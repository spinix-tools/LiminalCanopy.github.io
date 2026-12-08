from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric').inner_text()=='212.50 mm'
    assert page.locator('.wall').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#goal').fill('200'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert 'Target met' in page.locator('#result').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    assert len(Path(d.value.path()).read_text().splitlines())==8
    page.locator('#works').fill('500,1\n600,0'); page.locator('#run').click(); assert 'No feasible' in page.locator('#result').inner_text()
    page.locator('#works').fill('bad'); page.locator('#run').click(); assert page.locator('#save').is_disabled()
    page.locator('#reset').click(); assert page.locator('.metric').inner_text()=='212.50 mm'
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: example, recalculation, invalidation, CSV download, impossible/invalid input, reset, 390px width; no errors or external HTTP requests')
