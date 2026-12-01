from pathlib import Path
from playwright.sync_api import sync_playwright
import json, tempfile, shutil
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '700 ms' in page.locator('#metrics').inner_text()
    assert page.locator('#rows tr').count()==4
    assert page.locator('#save').is_enabled()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with tempfile.TemporaryDirectory() as d:
        with page.expect_download() as dl: page.locator('#save').click()
        path=Path(d)/'out.srt';dl.value.save_as(path)
        assert '00:00:01,200 --> 00:00:03,200\n窓の向こうに海が' in path.read_text()
        with page.expect_download() as dl: page.locator('#report').click()
        path=Path(d)/'out.json';dl.value.save_as(path)
        assert json.loads(path.read_text())['result']['minimum']==700
    page.locator('#budget').fill('699');assert not page.locator('#out').is_visible()
    page.locator('#run').click();assert page.locator('#save').is_disabled();assert '超過' in page.locator('#status').inner_text()
    page.locator('#locks').fill('1,2,4');page.locator('#run').click();assert '成立不能' in page.locator('#status').inner_text()
    page.locator('#src').fill('bad');page.locator('#run').click();assert not page.locator('#out').is_visible()
    page.locator('#file').set_input_files({'name':'example.srt','mimeType':'text/plain','buffer':b'1\n00:00:00,000 --> 00:00:01,000\nTest'})
    page.wait_for_function("document.getElementById('src').value.includes('Test')")
    page.locator('#locks').fill('');page.locator('#run').click();assert page.locator('#save').is_enabled()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not requests,requests
    print('PASS: sample, downloads, budget threshold, impossible lock, invalidation, file import, 390px; JS errors=0, HTTP requests=0')
    browser.close()
