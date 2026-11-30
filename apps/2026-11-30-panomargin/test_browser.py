from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#checks input').count()==18
    assert '18 枚' in page.locator('#metrics').inner_text()
    page.locator('#checks input').first.check()
    assert '1 / 18' in page.locator('#progress').inner_text()
    with page.expect_download() as event: page.locator('#export').click()
    data=json.loads(Path(event.value.path()).read_text());assert data['completed'][0] and len(data['centers'])==18
    page.locator('#error').fill('0');assert not page.locator('#results').is_visible()
    page.locator('#run').click();assert page.locator('#checks input').count()==10
    page.locator('#steps').fill('17');page.locator('#run').click();assert page.locator('#export').is_disabled()
    page.locator('#steps').fill('<script>alert(1)</script>');page.locator('#run').click();assert not page.locator('#results').is_visible()
    page.locator('#reset').click();assert page.locator('#checks input').count()==18
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('PASS: inline HTML, checklist, JSON, recalculation, impossible/invalid input, reset, 390px, 0 page errors, 0 HTTP requests')
