from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#cards .card').count()==24
    assert '比較完了' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=False)
    with page.expect_download() as d:page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text())
    assert len(report['cards'])==24 and report['stats'][0]['coverage']>report['stats'][1]['coverage']
    page.locator('#checkpoint').fill('16');assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert '100.0%' in page.locator('#bars').inner_text()
    page.locator('#cardData').fill('[]');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#generate').click();page.locator('#checkpoint').fill('10');page.locator('#run').click()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=False)
    page.emulate_media(media='print');assert page.locator('#results').is_hidden() and page.locator('#cards').is_visible()
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium HTML direct load, download JSON, input invalidation, invalid input, regeneration, 390px layout, print CSS, no JS errors/HTTP requests: PASS')
