from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, io
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#scores strong').all_text_contents()==['10 点','7 点','0 点']
    assert page.locator('#plan').inner_text()=='踏む：2 / 離す：12 ステップ'
    page.select_option('#mode','64'); assert page.locator('#plan').inner_text()=='踏む：2 / 離す：5 ステップ'
    page.click('#play'); page.wait_for_timeout(200); assert page.evaluate('ctx.state')=='running'; assert page.evaluate('voices.length')==5
    page.click('#stop'); assert page.evaluate('voices.length')==0
    page.click('#goal'); page.wait_for_timeout(100); assert page.evaluate('voices.length')==5; page.click('#stop')
    with page.expect_download() as d: page.click('#csv')
    rows=list(csv.DictReader(io.StringIO(Path(d.value.path()).read_text())))
    assert len(rows)==15 and rows[10]['result']=='12'
    page.fill('#notes','60,0,1,0'); assert not page.locator('#results').is_visible(); page.click('#run'); assert page.locator('#error').inner_text()
    page.click('#reset'); assert page.locator('#results').is_visible()
    page.fill('#weight','1'); page.click('#run'); assert page.locator('#results').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    print('PASS Chromium: input, mode, audio scheduling/stop, CSV, validation, reset, 390px, no page errors/network')
    browser.close()
