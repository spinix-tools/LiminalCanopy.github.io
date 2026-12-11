from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '65.0%' in page.locator('#metrics').inner_text()
    assert '確定できない' in page.locator('#verdict').inner_text()
    page.screenshot(path=str(Path(__file__).with_name('desktop.png')),full_page=True)
    page.locator('#day').fill('2');assert page.locator('#out').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert 'A群が' in page.locator('#verdict').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    csv=Path(d.value.path()).read_text();assert '2,4,4,20,2,2,20' in csv
    page.locator('#a').fill('2,21');page.locator('#run').click();assert page.locator('#out').is_hidden() and '累積数' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#out').is_visible()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(Path(__file__).with_name('mobile.png')),full_page=True)
    assert not errors and not network,(errors,network)
    print('Chromium: default, edit invalidation, compare, CSV download, invalid input, reset, 390px, zero JS errors/external HTTP PASS')
    browser.close()
