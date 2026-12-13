from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((Path(__file__).parent/'index.html').read_text())
    print('sample:',page.locator('#status').inner_text(),page.locator('#detail').inner_text())
    page.screenshot(path=str(Path(__file__).parent/'desktop.png'),full_page=True)
    page.locator('#tol').fill('0');page.locator('#run').click();assert '実行不能' in page.locator('#status').inner_text()
    page.locator('#apply').click();assert '実行可能' in page.locator('#status').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    data=Path(d.value.path()).read_text();assert 'ゆっくり確認しましょう' in data and data.count('-->')==3
    page.locator('#locks').fill('2');page.locator('#run').click();assert '実行不能' in page.locator('#status').inner_text() and page.locator('#apply').is_disabled()
    page.locator('#src').fill('bad');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '入力エラー' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(Path(__file__).parent/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('PASS: conflict, minimum apply, SRT download, locked impossibility, invalidation, mobile, zero external requests/errors')
    browser.close()
