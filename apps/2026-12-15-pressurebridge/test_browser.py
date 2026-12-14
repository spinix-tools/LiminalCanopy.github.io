from pathlib import Path
from playwright.sync_api import sync_playwright
import json, shutil
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which("chromium"),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':950},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#score').inner_text()=='15.11 → 4.69 pp'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#sim').fill('28');assert '50.00%' in page.locator('#preview').inner_text()
    page.locator('#b0').fill('20,20,20');page.locator('#b1').fill('50,50,50');page.locator('#b2').fill('80,80,80');assert '誤差増加' in page.locator('#warning').inner_text()
    page.locator('#a0').fill('28,28,28');assert page.locator('#result').is_hidden()
    page.locator('#sample').click();assert page.locator('#result').is_visible()
    page.locator('#pad').dispatch_event('pointerdown',{'pointerType':'mouse','buttons':1,'pressure':0.5});assert '測定しません' in page.locator('#live').inner_text()
    page.locator('#pad').dispatch_event('pointerdown',{'pointerType':'pen','buttons':1,'pressure':0.25});assert '25.00%' in page.locator('#live').inner_text()
    with page.expect_download() as d:page.locator('#save').click()
    data=json.loads(d.value.path().read_text());assert data['points']==[[0,0],[10,20],[28,50],[62,80],[100,100]]
    page.locator('#clear').click();assert page.locator('#result').is_hidden();page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close();print('Browser checks passed; synthetic pointer events only; 0 JS errors / external HTTP requests')
