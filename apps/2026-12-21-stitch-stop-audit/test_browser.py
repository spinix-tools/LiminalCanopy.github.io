from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#metrics b').all_text_contents()==['5','3','2','2']
    assert page.locator('#witness').inner_text()=='red：A → B → C'
    with page.expect_download() as dl: page.click('#save')
    assert json.loads(Path(dl.value.path()).read_text())['minimum']==3
    page.fill('#candidate','C B A D E F')
    assert page.locator('#out').is_hidden() and page.locator('#save').is_disabled()
    page.click('#run'); assert '順序違反' in page.locator('#violations').inner_text()
    assert page.locator('#metrics b').first.inner_text()=='無効'
    page.fill('#blocks','A,x,B,0\nB,y,A,0');page.fill('#candidate','A B');page.click('#run')
    assert '循環' in page.locator('#status').inner_text() and page.locator('#out').is_hidden()
    page.click('#reset');assert page.locator('#metrics b').all_text_contents()==['5','3','2','2']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.fill('#blocks','<img>,x,-,0');page.fill('#candidate','<img>');page.click('#run')
    assert page.locator('#optimal img').count()==0 and page.locator('#optimal').inner_text().startswith('<img>')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium HTML insertion, sample, witness, JSON download, invalidation, violations, cycle, reset, 390px, text escaping, zero page errors and HTTP requests')
