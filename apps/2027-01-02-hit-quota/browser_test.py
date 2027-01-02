from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#mass').inner_text()=='24.76%'
    assert page.locator('#quota').inner_text()=='8'
    for i in range(4,8): assert page.locator('#patterns .cells').nth(i).locator('.on').count()==8
    page.click('#reroll')
    for i in range(4,8): assert page.locator('#patterns .cells').nth(i).locator('.on').count()==8
    with page.expect_download() as d: page.click('#saveB')
    data=Path(d.value.path()).read_bytes(); assert data[:4]==b'MThd' and data.count(bytes([153,42,90]))==32
    with page.expect_download() as d: page.click('#csv')
    assert len(Path(d.value.path()).read_text().splitlines())==17
    page.click('#playB');page.wait_for_function("document.querySelector('#status').textContent==='再生中'");page.click('#stop');assert page.locator('#status').inner_text()==''
    page.fill('#k','1');assert page.locator('#out').is_hidden();page.click('#calc');assert page.locator('#quota').inner_text()=='不成立';assert page.locator('#samples').is_hidden()
    page.fill('#p','110');page.click('#calc');assert page.locator('#error').inner_text();assert page.locator('#out').is_hidden()
    page.click('#reset');assert page.locator('#quota').inner_text()=='8';assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS Chromium: generation, downloads, audio start/stop, invalidation, impossible/invalid inputs, reset, 390px, no page errors or requests')
