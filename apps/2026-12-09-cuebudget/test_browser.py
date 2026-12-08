from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1024,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==3
    print('Sample:',page.locator('.stats b').all_text_contents(),page.locator('#status').inner_text())
    with page.expect_download() as d: page.locator('#download').click()
    s=Path(d.value.path()).read_text();assert '今日は晴れです' in s and '公園まで歩いて行こう' in s
    page.locator('#locks').fill('2');assert not page.locator('#result').is_visible();page.locator('#run').click();assert page.locator('#result').is_visible();assert float(page.locator('#best').inner_text())>=12.5
    page.locator('#src').fill('bad');page.locator('#run').click();assert not page.locator('#result').is_visible()
    page.locator('#reset').click();assert page.locator('#result').is_visible()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: direct HTML, sample, download, lock, invalid input, reset, mobile; 0 JS errors / HTTP requests')
