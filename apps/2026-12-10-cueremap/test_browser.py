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
    assert page.locator('#status').inner_text().startswith('監査完了')
    assert page.locator('#mapped .byte').all_inner_texts()==['CH 1\n191','CH 2\n255','CH 3\n128','CH 4\n128','CH 5\n?']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#pick','2');assert page.locator('#mapped .byte').nth(0).inner_text()=='CH 1\n0'
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert len(data['reports'])==3 and data['reports'][0]['mapped']==[191,255,128,128,None]
    print('Sample aggregate:',data['worstRaw'],data['worstMapped'])
    page.fill('#new','x,1,1,+');assert page.locator('#save').is_disabled();page.click('#run');assert '重複' in page.locator('#status').inner_text();assert page.locator('#results').is_hidden()
    page.fill('#new','other,1,0,+');page.click('#run');assert '比較なし' in page.locator('#metrics').inner_text();page.click('#reset');assert page.locator('#save').is_enabled()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, cue selection, JSON download, invalidation, invalid input, no comparison, reset, 390px, zero JS errors/HTTP requests')
