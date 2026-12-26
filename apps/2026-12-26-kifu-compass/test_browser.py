from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844})
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    for i in range(18):
        page.locator('#flip').click()
        # pick an origin, verify feedback; correct answer is highlighted after submission.
        page.locator('#board button').first.click()
        assert page.locator('#board .good').count()==1
        assert page.locator('#next').is_enabled()
        page.locator('#next').click()
    assert 'Complete' in page.locator('#prompt').inner_text()
    page.locator('#reset').click()
    page.locator('#hint').click()
    assert 'Movement' in page.locator('#feedback').inner_text()
    page.locator('#explore').click()
    before=page.locator('#results table').inner_text()
    page.locator('#flip').click()
    assert page.locator('#results table').inner_text()==before
    page.locator('#side').select_option('-1')
    assert '△' in page.locator('#results').inner_text()
    page.locator('#piece').select_option('S')
    assert page.locator('#board button').count()==5
    page.locator('#board button').first.click()
    assert page.locator('#results tr').count() in (3,5)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('Chromium: 18 drills, rotation, hint, reset, explore, side and piece change, 390px, no JS errors or HTTP requests: PASS')
    browser.close()
