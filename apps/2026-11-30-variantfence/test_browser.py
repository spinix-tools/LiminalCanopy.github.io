from pathlib import Path
from playwright.sync_api import sync_playwright
import json

root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '8 混在ペア' in page.locator('#metrics').inner_text()
    assert 'language, format' in page.locator('#recommend').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#apply').click()
    assert '4 キー / 0 混在キー / 0 余分な分割' in page.locator('#metrics').inner_text()
    with page.expect_download() as info: page.locator('#save').click()
    result=json.loads(Path(info.value.path()).read_text())
    assert result['after']['mask']==3 and len(result['plans'])==8
    page.locator('#after input').nth(1).uncheck()
    assert page.locator('#report').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert '8 混在ペア' in page.locator('#metrics').inner_text()
    page.locator('#data').fill('{')
    page.locator('#load').click()
    assert page.locator('#controls').is_hidden() and page.locator('#error').inner_text()
    page.locator('#data').fill(json.dumps({'fields':['x'],'cases':[{'resource':'<img src=x onerror=alert(1)>','variant':'a','values':[None]},{'resource':'<img src=x onerror=alert(1)>','variant':'b','values':[None]}]}))
    page.locator('#load').click()
    assert page.locator('#apply').is_disabled() and page.locator('#groups img').count()==0
    page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('Chromium: sample, apply, download, invalidation, invalid JSON, impossible case, inert text, mobile, 0 errors / HTTP requests: PASS')
