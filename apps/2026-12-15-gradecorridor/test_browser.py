from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1000,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#peak').inner_text()=='3.60%'
    assert '超過' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#limit').fill('3.6');assert page.locator('#results').is_hidden()
    page.locator('#run').click();assert '成立します' in page.locator('#status').inner_text()
    with page.expect_download() as dl:page.locator('#save').click()
    data=json.loads(dl.value.path().read_text());assert data['fit'] and data['plan']['heights'][8]==55
    with page.expect_download() as dl:page.locator('#csv').click()
    lines=dl.value.path().read_text().splitlines();assert len(lines)==18 and lines[9].startswith('8,2000,55,')
    page.locator('#constraints').fill('8,55,65\n8,0,20');page.locator('#run').click();assert page.locator('#results').is_hidden() and '経路なし' in page.locator('#status').inner_text()
    page.locator('#constraints').fill('8,,65');page.locator('#run').click();assert '書式' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#peak').inner_text()=='3.60%'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('Chromium: sample, edit/invalidate, limit, JSON, CSV, impossible, invalid, reset, 390px, no JS errors or HTTP requests passed')
