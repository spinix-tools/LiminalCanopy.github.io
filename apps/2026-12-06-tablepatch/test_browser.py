from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '6枚 → 2枚（4枚削減）' in page.locator('#summary').inner_text()
    assert page.locator('#metrics').inner_text().splitlines()==['維持','4枚','移動','4枚','新規印刷','2枚','余剰隔離','7枚']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#rows input').first.check()
    assert '完了 1 /' in page.locator('#progress').inner_text()
    with page.expect_download() as d: page.locator('#export').click()
    csv=Path(d.value.path()).read_text(); assert csv.startswith('type,id,revision,from,to,quantity,done\n') and csv.splitlines()[1].endswith(',1')
    page.locator('#target').fill('STOCK,A,r1,1')
    assert page.locator('#export').is_disabled() and page.locator('#result').is_hidden()
    page.locator('#run').click(); assert '確認' in page.locator('#status').inner_text()
    page.locator('#reset').click(); assert '完了 0 /' in page.locator('#progress').inner_text()
    page.locator('#current').fill('');page.locator('#target').fill('T1,A,r2,2');page.locator('#run').click();assert '2枚 → 2枚' in page.locator('#summary').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium set_content, sample, checklist, CSV, invalidation, reset, empty stock, 390px, no JS errors or HTTP requests: PASS')
    b.close()
