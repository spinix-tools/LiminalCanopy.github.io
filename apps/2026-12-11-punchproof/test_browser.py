from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats').inner_text().splitlines()==['定義差分','1','判定差 / 合成カード','12 / 45','別ID成立','1']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.select_option('#filter','all');assert page.locator('#cases tbody tr').count()==45
    with page.expect_download() as d:page.click('#save')
    import json
    assert len(json.loads(Path(d.value.path()).read_text())['cases'])==45
    page.fill('#actual','A:bad');assert page.locator('#save').is_disabled();page.click('#run');assert '入力エラー' in page.locator('#message').inner_text()
    page.click('#sample');page.select_option('#mode','exact');assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#cross tbody tr').count()==0
    page.click('#sample');page.select_option('#filter','diff');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: HTML set_content, sample, filter, JSON download, invalidation, strict mode, mobile width, no JS errors or HTTP requests')
