from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#summary .stat b').all_text_contents()==['12','14','11','1']
    assert page.locator('tbody tr').count()==8
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#notes').fill('F3@1 F3@6')
    assert page.locator('#save').is_disabled()
    page.locator('#jump').fill('4');page.locator('#run').click()
    assert '満たせません' in page.locator('#summary').inner_text()
    page.locator('#sample').click()
    with page.expect_download() as d:page.locator('#save').click()
    csv=Path(d.value.path()).read_text();assert csv.splitlines()[-1]=='8,F3,6,4,1'
    page.locator('#reach').fill('');page.locator('#run').click();assert page.locator('.error').count()==1
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('PASS: Chromium set_content, input/reset, infeasible, empty input, CSV, 390px, no page errors or HTTP requests')
