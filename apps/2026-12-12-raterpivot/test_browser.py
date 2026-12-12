from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1240,'height':900},accept_downloads=True)
    errors=[]; remote=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#status').inner_text()=='6件の適合候補'
    assert '69.15%' in page.locator('#base').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('.pick').nth(1).click()
    assert '失われるカテゴリ間の区別' in page.locator('#detail').inner_text()
    page.locator('#protect').fill('A:B')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert page.locator('#status').inner_text()=='5件の適合候補'
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text())
    assert len(report['candidates'])==5 and all(c['map'][0]!=c['map'][1] for c in report['candidates'])
    page.locator('#matrix').fill('1,,2\n3,4');page.locator('#run').click()
    assert page.locator('#status').get_attribute('class')=='error' and page.locator('#save').is_disabled()
    page.locator('#reset').click()
    assert page.locator('#status').inner_text()=='6件の適合候補'
    page.locator('#sort').select_option('kappa');page.locator('#run').click()
    assert page.locator('.pick').count()==6
    page.locator('#groups').fill('2');page.locator('#protect').fill('A:B,A:C,B:C');page.locator('#run').click()
    assert '0件' in page.locator('#status').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not remote,(errors,remote)
    print('Chromium UI, selection, constraints, JSON, invalidation, invalid input, reset, sorting, empty result, mobile: PASS; JS errors=0; HTTP requests=0')
    browser.close()
