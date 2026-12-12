from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    def metrics():return tuple(int(page.locator('#'+i).inner_text()) for i in ['loose','critical','worst'])
    assert metrics()==(0,3,21)
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#ranking button').first.click();assert page.locator('.cell.failed').count()==1;assert page.locator('.cell.lost').count()==21
    page.locator('#fault').select_option('');page.locator('.cell').nth(9*16+4).click();assert metrics()==(0,0,0)
    page.locator('#undo').click();assert metrics()==(0,3,21)
    page.locator('summary').click();page.locator('#input').fill('bad');page.locator('#load').click();assert '16行' in page.locator('#status').inner_text();assert metrics()==(0,3,21)
    page.locator('#sync').click();page.locator('#load').click();assert metrics()==(0,3,21)
    with page.expect_download() as download:page.locator('#export').click()
    d=json.loads(Path(download.value.path()).read_text());assert d['report']['worst']==21 and len(d['grid'].splitlines())==16
    page.locator('#clear').click();assert metrics()==(0,0,0);page.locator('#sample').click();assert metrics()==(0,3,21)
    page.locator('summary').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, failure overlay, reinforcement, undo, invalid import, roundtrip, JSON download, reset, mobile width; no JS errors or HTTP requests')
