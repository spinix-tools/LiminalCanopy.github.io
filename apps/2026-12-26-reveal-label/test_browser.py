from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text());assert page.locator('#rows tr').count()==8
    page.select_option('#filter','future');assert page.locator('#rows tr').count()==2
    with page.expect_download() as d:page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert len(data['intervals'])==8
    page.fill('#rules','A|0|10|X|Y\nA|9|20|Y|N');assert page.locator('#save').is_disabled();page.click('#run');assert '重複' in page.locator('#message').inner_text();page.click('#sample');assert page.locator('#rows tr').count()==8
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth');assert not errors and not net,(errors,net);print('Chromium HTML injection: sample, filter, JSON, invalidation, overlap rejection, reset, mobile width, no HTTP or page errors passed');b.close()
