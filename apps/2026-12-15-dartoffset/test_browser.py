from pathlib import Path
import json, os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert 'x -13 mm / y 0 mm' in page.locator('#results').inner_text()
    assert '8/10 (80.0%)' in page.locator('#results').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#save')
    data=json.loads(Path(d.value.path()).read_text());assert data['x']==-13 and data['b1']['hits']==8 and len(data['a'])==10
    page.fill('#b','0,0\n0,0\n0,0');assert page.is_disabled('#save');page.click('#run');assert '減少' in page.locator('#verdict').inner_text();assert 'x -13 mm' in page.locator('#results').inner_text()
    page.fill('#cap','');page.click('#run');assert page.is_disabled('#save') and '条件を入力' in page.locator('#error').inner_text()
    page.click('#clear');page.locator('#board').click(position={'x':220,'y':220});assert len(page.locator('#a').input_value().splitlines())==1;assert page.locator('#board circle[fill="#287756"]').count()==1
    page.select_option('#batch','b');page.locator('#board').click(position={'x':220,'y':220});assert page.locator('#b').input_value();page.click('#undo');assert page.locator('#b').input_value()==''
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium sample, download, holdout failure, invalidation, board entry/undo, 390px, 0 JS errors/HTTP requests')
