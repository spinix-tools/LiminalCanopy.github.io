from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':850},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    assert page.locator('#rows tr').count()==5
    assert '3.50' in page.locator('#stats').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    assert Path(d.value.path()).read_text().splitlines()==['hole,start,end,next_gap','1,6,7,13','2,21,22,14','3,37,38,16','4,55,56,19','5,76,77,']
    page.locator('#locked').fill('3:38'); assert not page.locator('#result').is_visible()
    page.locator('#run').click(); assert not page.locator('#result').is_visible()
    page.locator('#locked').fill('3:36'); page.locator('#run').click(); assert page.locator('#result').is_visible(); assert '36–37' in page.locator('#rows').inner_text()
    page.locator('#blocked').fill('6'); page.locator('#run').click(); assert 'No feasible' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#result').is_visible()
    page.locator('#n').fill(''); page.locator('#run').click(); assert 'Invalid limits' in page.locator('#error').inner_text()
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close()
print('Chromium: direct HTML, CSV, locks, impossible, invalid input, reset, mobile, zero JS errors / HTTP requests passed')
