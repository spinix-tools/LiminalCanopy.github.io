from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#error').inner_text()=='2.00目'
    assert page.locator('#events').inner_text()=='8回'
    assert page.locator('#body tr').count()==24
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#csv').click()
    lines=Path(dl.value.path()).read_text().splitlines();assert len(lines)==25 and lines[-1].split(',')[2]=='64'
    page.locator('#blocked').fill('1-24');assert page.locator('#result').is_hidden()
    page.locator('button[type=submit],#form button').first.click();assert '実行不能' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert page.locator('#result').is_visible()
    page.locator('#parity').select_option('even');page.locator('#form button').first.click();assert page.locator('#result').is_visible();assert all(int(t.split()[0])%2==0 for t in page.locator('#body tr.change td:first-child').all_inner_texts())
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: HTML injection, default, CSV, invalidation, impossible, parity, reset, 390px, no errors or external HTTP')
