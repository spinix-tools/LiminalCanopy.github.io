from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).resolve().parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];net=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:net.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((p/'index.html').read_text());assert '合格' in page.locator('#status').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    for id in ['save1','save2','report']:
        with page.expect_download() as d:page.locator('#'+id).click()
        data=Path(d.value.path()).read_text()
        if id=='report':assert json.loads(data)['result']['repair']==2
        else:assert '<svg' in data and 'width="60mm"' in data
    page.locator('#first button[aria-pressed=true]').first.click();assert page.locator('#save1').is_disabled();assert '要修正' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#mm').fill('0');assert page.locator('#save1').is_disabled()
    page.locator('#source').fill('bad');assert page.locator('#report').is_disabled();page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True);assert not errors and not net,(errors,net)
    browser.close()
print('PASS: 3 downloads, manual bridge, validation, stale results, reset, mobile width, 0 JS errors/HTTP requests')
