from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#a').is_disabled()
    page.locator('#freq').select_option('4000');page.locator('#start').click()
    page.locator('#play').click();page.locator('#stop').click();assert page.locator('#a').is_disabled()
    page.locator('#play').click();page.wait_for_function("!document.querySelector('#a').disabled",timeout=8000)
    page.locator('#a').click();assert page.locator('#progress').get_attribute('value')=='1'
    assert page.locator('#a').is_disabled()
    with page.expect_download() as d:page.locator('#csv').click()
    with open(d.value.path()) as f:rows=list(csv.DictReader(f))
    assert len(rows)==1 and rows[0]['frequency_hz']=='4000' and rows[0]['answer']=='A'
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#start').click();assert page.locator('#progress').get_attribute('value')=='0';assert page.locator('#csv').is_disabled()
    assert not errors and not remote,(errors,remote)
    browser.close();print('Chromium: start, stop, replay, answer, CSV, reset, 390px, no JS errors/HTTP passed')
