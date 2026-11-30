from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,executable_path=shutil.which('chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert [page.locator('#'+k).inner_text() for k in ('exposed','hidden','same','reason')]==['2','1','4','1']
    assert page.locator('#rows tr').count()==7
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','changed');assert page.locator('#rows tr').count()==3
    page.click('#swap');assert page.locator('#exposed').inner_text()=='1';assert page.locator('#hidden').inner_text()=='2'
    page.click('#sample')
    with page.expect_download() as d:page.click('#download')
    data=json.loads(Path(d.value.path()).read_text());assert len(data['rows'])==7 and data['rows'][0]['kind']=='exposed'
    page.fill('#after','[abc]');assert page.locator('#download').is_disabled();page.click('#run');assert '未対応' in page.locator('#message').inner_text()
    page.fill('#after','');page.fill('#paths','<img src=x onerror=alert(1)>');page.click('#run');assert page.locator('#rows img').count()==0;assert '<img' in page.locator('#rows').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close();print('Chromium: sample, filter, swap, JSON, invalidation, unsupported rule, literal rendering, 390px layout; 0 page errors / HTTP requests')
