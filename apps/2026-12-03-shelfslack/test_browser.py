from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1200,'height':1000}, accept_downloads=True)
    errors, requests = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: requests.append(r.url) if r.url.startswith(('http:', 'https:')) else None)
    page.set_content((root/'index.html').read_text(encoding='utf-8'))
    assert '550 mm' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'), full_page=True)
    with page.expect_download() as download:
        page.locator('#save').click()
    data = json.loads(Path(download.value.path()).read_text())
    assert data['movedWidth']==550 and data['movedCount']==2
    page.locator('#reserve').fill('90')
    assert page.locator('#save').is_disabled() and not page.locator('#result').inner_text()
    page.locator('#run').click()
    assert '配置できません' in page.locator('#status').inner_text()
    page.locator('#reset').click()
    page.locator('#blocks').fill('<img src=x onerror=alert(1)>,20,0')
    page.locator('#run').click()
    assert page.locator('#result img').count()==0 and '<img' in page.locator('#result').inner_text()
    page.locator('#caps').fill('')
    page.locator('#run').click()
    assert page.locator('#save').is_disabled()
    page.locator('#reset').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests, (errors,requests)
    print('PASS: browser sample, download, invalidation, impossible, literal HTML, invalid input, reset, mobile; zero page errors/HTTP requests')
    browser.close()
