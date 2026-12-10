from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['8','0','33']
    assert page.locator('#rows tr').count()==3
    page.locator('#pick').select_option('2')
    assert '24:10' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert report['totals']==dict(aFail=5,bFail=13,regress=8,improve=0)
    page.locator('#new').fill('wrong'); assert page.locator('#result').is_hidden(); page.locator('#run').click(); assert '不正時刻' in page.locator('#status').inner_text()
    page.locator('#sample').click(); page.locator('#new').fill(''); page.locator('#run').click(); assert page.locator('#stats b').all_text_contents()==['28','0','33']
    page.locator('#sample').click(); page.locator('#delay').fill('0'); page.locator('#run').click(); assert page.locator('#stats b').all_text_contents()==['0','0','3']
    page.locator('#sample').click(); page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, selection, JSON download, invalid/empty inputs, reset, delay=0, mobile, zero page errors and HTTP requests')
