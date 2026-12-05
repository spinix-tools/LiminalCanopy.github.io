from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '7 / 28' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#radius').fill('0')
    assert not page.locator('#result').is_visible()
    page.locator('#run').click(); assert '1 / 28' in page.locator('#metrics').inner_text()
    page.locator('#file').set_input_files({'name':'demo.csv','mimeType':'text/csv','buffer':b'x,y\n0,0\n3,4\n0,0'})
    page.wait_for_function("document.getElementById('status').textContent === '3枚を監査しました'")
    with page.expect_download() as d:page.locator('#json').click()
    a=json.loads(Path(d.value.path()).read_text()); assert a['pairs']==1 and a['rows'][1]['nearest']==5
    with page.expect_download() as d:page.locator('#save').click()
    assert Path(d.value.path()).read_text().splitlines()[2]=='2,3,4,0,5,5'
    page.locator('#data').fill('x,y\n1,2\n,3');page.locator('#run').click();assert not page.locator('#result').is_visible()
    assert 'データ2行目' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert '7 / 28' in page.locator('#metrics').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium set_content: demo, invalidation, threshold, CSV import, JSON/CSV downloads, invalid input, reset, mobile, no HTTP or JS errors passed')
