from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('.stat b').all_text_contents()==['4/4','5/15 通り','2/4','49/60']
    page.locator('[data-r="0"]').click()
    assert page.locator('.stat b').all_text_contents()[2]=='3/4'
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['base']['worst']==3
    page.locator('#matrix input').first.uncheck(); assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert page.locator('#export').is_enabled()
    page.locator('#people').select_option('2'); assert page.locator('#abs').input_value()=='1'; assert page.locator('#export').is_disabled()
    page.locator('#reset').click(); assert page.locator('#matrix input').count()==24
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, training, download, invalidation, resizing, reset, 390px, no errors or external requests: PASS')
    browser.close()
