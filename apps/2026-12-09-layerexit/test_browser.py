from pathlib import Path
from playwright.sync_api import sync_playwright
import json

root = Path(__file__).resolve().parent
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 1200, 'height': 1000}, accept_downloads=True)
    errors, requests = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: requests.append(r.url))
    page.set_content((root / 'index.html').read_text())
    assert page.locator('#reachable').inner_text() == '4'
    assert page.locator('#traps').inner_text() == '2'
    page.locator('#keys button').nth(1).click()
    assert page.locator('#current').inner_text() == '有効層: 0 + 2'
    page.locator('#filter').select_option('trap')
    assert page.locator('#states tr').count() == 2
    page.locator('#repair').click()
    assert page.locator('#traps').inner_text() == '0'
    page.locator('#keys button').nth(1).click()
    page.locator('#keys button').nth(3).click()
    assert page.locator('#current').inner_text() == '有効層: 0'
    with page.expect_download() as d:
        page.locator('#download').click()
    report = json.loads(Path(d.value.path()).read_text())
    assert len(report['states']) == 4 and all(s['returnPath'] is not None for s in report['states'])
    page.locator('#layout').fill('MO(1)\nNO')
    assert page.locator('#results').is_hidden()
    page.locator('#run').click()
    assert page.locator('#error').inner_text()
    page.locator('#sample').click()
    page.locator('#filter').select_option('all')
    page.screenshot(path=str(root/'desktop.png'), full_page=True)
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'), full_page=True)
    assert not errors, errors
    assert not [r for r in requests if r.startswith(('http:','https:'))], requests
    browser.close()
print('PASS: Chromium inline HTML, sample/repair, simulation, filter, JSON download, invalidation, rejection, mobile, no external HTTP/JS errors')
