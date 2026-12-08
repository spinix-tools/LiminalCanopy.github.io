from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    path=Path(__file__).with_name('index.html').resolve()
    try:
        page.goto(path.as_uri()); mode='file URL'
    except Exception:
        page.close(); page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True); page.on('pageerror',lambda e:errors.append(str(e))); page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None); page.set_content(path.read_text()); mode='set_content'
    assert '5折' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
    page.screenshot(path=str(path.with_name('desktop.png')),full_page=True)
    with page.expect_download() as d: page.locator('#csv').click()
    data=Path(d.value.path()).read_text(); assert data.startswith('signature,sheet,front_left');assert len(data.splitlines())==13
    page.locator('#pages').fill('8');assert page.locator('#csv').is_disabled()
    page.locator('#max').fill('1');page.locator('#centers').fill('4');page.locator('#avoid').fill('');page.locator('#run').click();assert 'ありません' in page.locator('#status').inner_text()
    page.locator('#centers').fill('3');page.locator('#run').click();assert '偶数' in page.locator('#status').inner_text()
    page.locator('#centers').fill('');page.locator('#binding').select_option('rtl');page.locator('#run').click();assert '1 ｜ 4' in page.locator('#sheets').inner_text()
    page.locator('#reset').click();assert '5折' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(path.with_name('mobile.png')),full_page=True)
    assert not errors,errors;assert not requests,requests
    print('PASS: Chromium '+mode+'; default, CSV, invalidation, infeasible, invalid, RTL, reset, 390px, no errors/network')
    browser.close()
