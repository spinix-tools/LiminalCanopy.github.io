from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats b').all_text_contents()==['8.800 s','1.200 s','1.000 s','2 件']
    assert page.locator('#rows tr').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d:page.click('#save')
    assert 'A_only,6000,6200,200,no' in Path(d.value.path()).read_text()
    page.fill('#threshold','1000');assert page.locator('#save').is_disabled();page.click('#run');assert page.locator('#stats b').last.inner_text()=='2 件'
    page.fill('#offset','-2000');page.click('#run');assert page.locator('#error').inner_text()
    page.click('#sample');page.fill('#b','bad');page.click('#run');assert page.locator('#error').inner_text()
    page.click('#sample');page.locator('#fb').set_input_files({'name':'sample.srt','mimeType':'text/plain','buffer':b'1\n00:00:01,000 --> 00:00:05,000\n<script>alert(1)</script>'});page.wait_for_function("document.querySelector('#b').value.includes('<script>')");page.click('#run');assert page.locator('#stats b').first.inner_text()=='4.000 s'
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium set_content, sample, CSV, validation, file input, mobile layout; zero JS errors / HTTP requests')
