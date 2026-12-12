from pathlib import Path
from playwright.sync_api import sync_playwright
import json, shutil
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text()=='計算完了'
    assert '68 → 56' in page.locator('#result').inner_text()
    assert '29 → 15' in page.locator('#result').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as dl: page.locator('#save').click()
    report=json.loads(Path(dl.value.path()).read_text())
    assert report['rows'][0]['optimized']['path']==[5,7,4]
    page.locator('#weight').fill('0'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '39 → 39' in page.locator('#result').inner_text()
    page.locator('#parts').fill('Flute | 0 | 3');page.locator('#run').click();assert '上限内の候補なし' in page.locator('#result').inner_text()
    page.locator('#keys').fill('NO');page.locator('#run').click();assert page.locator('#save').is_disabled();assert '不正' in page.locator('#status').inner_text()
    page.locator('#reset').click();assert '68 → 56' in page.locator('#result').inner_text()
    page.locator('#parts').fill('<img src=x onerror=alert(1)> | 0 | 7');page.locator('#run').click();assert page.locator('#result img').count()==0
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: inline HTML, sample, download, weight, impossible, invalid input, reset, text escaping, mobile, zero JS errors/HTTP requests')
