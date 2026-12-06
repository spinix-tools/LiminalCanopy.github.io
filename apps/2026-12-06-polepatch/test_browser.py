from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '成立 — 6面 / 4関係' in page.locator('#out').inner_text()
    assert page.locator('.tile').count()==6
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    csv=Path(d.value.path()).read_text();assert 'armA,S,?,0' in csv and 'tile,S,?,1' in csv
    page.locator('#conflict').click();assert '不成立' in page.locator('#out').inner_text();assert page.locator('#out li').count()==4
    assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.locator('#ports').fill('A,?');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '面ID' in page.locator('#out').inner_text()
    page.locator('#ports').fill('<img>,N');page.locator('#run').click();assert page.locator('#out img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: direct HTML loading, sample, contradiction, CSV download, invalidation, malformed ID, 390px, no page errors or HTTP requests')
