from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    # Prefer actual local file; use same HTML content if runtime policy blocks file URL.
    mode='file URL'
    try: page.goto((root/'index.html').as_uri())
    except Exception:
        mode='set_content';page.close();page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
        page.on('pageerror',lambda e: errors.append(str(e)));page.on('request',lambda r: requests.append(r.url))
        page.set_content((root/'index.html').read_text())
    assert page.locator('.big').inner_text()=='4 通り'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#known').fill('0,0,1,1,2');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('.big').inner_text()=='1 通り'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['witness']==[0,0,1,1,2]
    page.locator('#known').fill('0,0,0,1,2');page.locator('#run').click();assert page.locator('.big').inner_text()=='0 通り';assert 'R3' in page.locator('.summary').inner_text()
    page.locator('#scores').fill('A,1!!');page.locator('#run').click();assert page.locator('#save').is_disabled();assert '整数' in page.locator('#result').inner_text()
    page.locator('#reset').click();assert page.locator('.big').inner_text()=='4 通り'
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not [x for x in requests if x.startswith(('http://','https://'))],requests
    print('PASS: Chromium',mode,'sample, fixed profile, contradiction, validation, reset, JSON download, 390px layout; no JS errors or HTTP requests')
    browser.close()
