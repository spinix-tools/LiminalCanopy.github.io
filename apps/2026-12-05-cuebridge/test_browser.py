from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '5500 ms' in page.locator('#metrics').inner_text()
    assert '2500 ms' in page.locator('#metrics').inner_text()
    assert '1000 ms' in page.locator('#metrics').inner_text()
    assert page.locator('#rows tr').count()==7
    page.select_option('#filter','risk'); assert page.locator('#rows tr').count()==3
    page.select_option('#filter','multi'); assert page.locator('#rows tr').count()==1
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['both']==5500 and len(data['rows'])==7
    page.fill('#offset','-1');assert page.locator('#results').is_hidden();page.click('#run');assert '負' in page.locator('#status').inner_text()
    page.click('#sample');page.locator('#fb').set_input_files({'name':'sample.srt','mimeType':'text/plain','buffer':b'1\n00:00:00,000 --> 00:00:01,000\nHello'})
    page.wait_for_function("document.getElementById('b').value.endsWith('Hello')");page.click('#run');assert '1000 ms' in page.locator('#metrics').inner_text()
    page.click('#sample');page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, filters, JSON download, invalidation, negative offset, file import, 390px, no errors/HTTP')
