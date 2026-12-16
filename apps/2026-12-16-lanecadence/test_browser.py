from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.lane').count()==3
    assert '60秒' in page.locator('.lane').first.inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#available').fill('2');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert '追加 1' in page.locator('#verdict').inner_text()
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['extra']==1 and data['solution']['count']==3
    page.locator('#times').fill('41');page.locator('#low').fill('0');page.locator('#high').fill('0');page.locator('#run').click();assert '成立する編成なし' in page.locator('#status').inner_text()
    page.locator('#times').fill('bad');page.locator('#run').click();assert '整数秒' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('.lane').count()==3
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close();print('PASS: Chromium direct HTML, sample, insufficient lanes, infeasible, invalid input, reset, actual JSON download, 390px; 0 JS errors / HTTP requests')
