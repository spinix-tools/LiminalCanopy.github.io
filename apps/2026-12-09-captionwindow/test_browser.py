from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '6.500秒' in page.locator('#stats').inner_text()
    assert '86.7%' in page.locator('#stats').inner_text()
    assert page.locator('#rows tr').count()==2
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#threshold').fill('600');assert not page.locator('#results').is_visible();page.locator('#run').click();assert page.locator('#rows tr').count()==0
    with page.expect_download() as d:page.locator('#export').click()
    r=json.loads(Path(d.value.path()).read_text());assert r['totals']==[3000,500,500,6500]
    page.locator('#threshold').fill('0');page.locator('#shift').fill('-500');page.locator('#run').click();assert '86.7%' in page.locator('#stats').inner_text();assert '00:00:00.500' in page.locator('#rows').inner_text()
    page.locator('#left').fill('bad');page.locator('#run').click();assert not page.locator('#results').is_visible() and '形式不正' in page.locator('#status').inner_text()
    page.locator('#fa').set_input_files({'name':'test.srt','mimeType':'text/plain','buffer':b'1\n00:00:01,000 --> 00:00:02,000\nhi'});page.wait_for_function("document.getElementById('left').value.includes('hi')")
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not network,network
    browser.close()
print('PASS: sample, threshold/invalidation, JSON download, shift, invalid input, file load, reset, 390px layout, no page errors or HTTP requests')
