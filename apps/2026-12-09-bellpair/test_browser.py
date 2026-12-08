from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text()); page.locator('#results').wait_for(state='visible')
    print('Sample metrics:',page.locator('#metrics').inner_text())
    print('Sample pairs:',page.locator('#table').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    text=Path(d.value.path()).read_text(); assert text.startswith('pair,bell1,bell2,song1,song2,song3\n'); assert len(text.splitlines())==5
    page.locator('#locks').fill('C5,E5'); assert not page.locator('#results').is_visible(); page.locator('#run').click(); assert 'C5 / E5' in page.locator('#table').inner_text()
    page.locator('#span').fill('1');page.locator('#run').click();assert 'ありません' in page.locator('#status').inner_text();assert not page.locator('#results').is_visible()
    page.locator('#notes').fill('<script>,2\nC5,2');page.locator('#run').click();assert '行 1' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#results').is_visible()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    print('Chromium HTML direct load, CSV, fixed pairs, impossible, invalid, reset, 390px, no JS errors or HTTP: PASS')
    browser.close()
