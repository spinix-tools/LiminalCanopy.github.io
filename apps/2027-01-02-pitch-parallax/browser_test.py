from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#up').is_disabled()
    page.click('#example');page.wait_for_function('!playing');assert '基音は上昇' in page.locator('#status').inner_text()
    page.click('#start');page.click('#play');assert page.locator('#up').is_disabled();page.click('#stop');assert page.locator('#up').is_disabled()
    page.click('#play');page.wait_for_function('!playing');assert page.locator('#up').is_enabled();page.click('#up');assert page.locator('#graph svg').count()==1
    assert page.locator('#down').is_disabled();assert page.locator('#next').is_enabled()
    with page.expect_download() as dl: page.click('#csv')
    assert len(Path(dl.value.path()).read_text().splitlines())==2
    page.click('#next');assert page.locator('#up').is_disabled()
    # Exercise remaining UI transitions without waiting for 23 more audio pairs.
    for _ in range(23):
        page.evaluate('heard=true;render()');page.click('#down');page.click('#next')
    assert '完了' in page.locator('#progress').inner_text()
    assert page.locator('#scores').inner_text().count('/ 8')==3
    with page.expect_download() as dl: page.click('#csv')
    assert len(Path(dl.value.path()).read_text().splitlines())==25
    page.click('#start');assert page.locator('#csv').is_disabled()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    assert not requests,requests
    b.close()
print('Chromium UI, 2 full audio pairs + stop, 24-answer UI flow, CSV, reset, 390px and no errors/HTTP: PASS')
