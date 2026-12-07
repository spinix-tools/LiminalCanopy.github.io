from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert '490' in page.locator('#stats').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#check').click(); assert '両方' in page.locator('#status').inner_text()
    answers=page.evaluate('deck[pos].map(q=>q.type)')
    page.select_option('#choice0',answers[0]);page.select_option('#choice1',answers[1]);page.locator('#check').click()
    assert '2 / 2' in page.locator('#stats').inner_text();assert page.locator('#answer0').is_visible();assert page.locator('#check').is_disabled()
    page.locator('#next').click();assert '対 2 /' in page.locator('#stats').inner_text();assert not page.locator('#answer0').is_visible()
    page.select_option('#sign','-1');page.select_option('#focus','both');assert '0 / 0' in page.locator('#stats').inner_text()
    with page.expect_download() as d:page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['pairs'];assert all(x[0]['delta']<0 and any(q['type']=='both' for q in x) for x in data['pairs'])
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium: direct HTML, initial display, missing choices, scoring, next/reset, JSON download, mobile width passed; no page errors or HTTP requests')
