from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#summary').inner_text()=='共通成立 1 / 5 候補'
    assert '80秒' in page.locator('#detail').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#split','2');assert '超過' in page.locator('#detail').inner_text() or 'なし' in page.locator('#detail').inner_text()
    page.select_option('#split','3')
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['best']['common']['total']==80 and data['selected']==3
    page.fill('#pad','79');assert page.locator('#results').is_hidden();page.click('#run');assert '共通成立なし' in page.locator('#summary').inner_text()
    page.fill('#vendors','broken');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#results').is_hidden()
    page.click('#reset');assert '80秒' in page.locator('#detail').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: inline HTML, sample, selection, JSON download, stale result invalidation, invalid input, reset, mobile width, no HTTP or JS errors')
