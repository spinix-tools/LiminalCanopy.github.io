from pathlib import Path
import json, shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or p.chromium.executable_path,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((root/'index.html').read_text())
    assert page.locator('#matches').inner_text()=='11'
    assert page.locator('#mismatches').inner_text()=='1'
    assert page.locator('#preview .conflict').count()==1
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    j=json.loads(Path(d.value.path()).read_text()); assert j['selected']['dx']==3 and j['selected']['mismatch']==1
    with page.expect_download() as d: page.locator('#csv').click()
    assert 'C,A,D,B,B,!,E,F' in Path(d.value.path()).read_text()
    page.locator('#choice').select_option('1'); assert page.locator('#mismatches').inner_text()=='2'
    page.locator('#clean').click(); assert page.locator('#mismatches').inner_text()=='0'
    page.locator('#b').fill('<img>'); assert page.locator('#results').is_hidden()
    page.locator('#run').click(); assert page.locator('#results').is_hidden() and page.locator('#status').get_attribute('class')=='warn'
    page.locator('#sample').click(); assert page.locator('#results').is_visible()
    page.set_viewport_size({'width':390,'height':844}); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    assert not [r for r in requests if r.startswith(('http:','https:'))],requests
    browser.close()
print('PASS: HTML loaded directly, sample/selection, both downloads, validation/reset, mobile, no JS errors/HTTP requests')
