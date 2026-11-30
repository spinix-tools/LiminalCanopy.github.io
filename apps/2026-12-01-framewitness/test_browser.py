from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==6
    assert page.locator('#stats strong').all_text_contents()==['6','3','2','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#only').check(); assert page.locator('#rows tr').count()==3
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['rows'][3]['delta']==-108
    with page.expect_download() as d: page.locator('#fixed').click()
    assert '01:00:03;18' in Path(d.value.path()).read_text()
    page.locator('#rate').select_option('60'); assert page.locator('#save').is_disabled()
    page.locator('#sample').click(); assert page.locator('#stats strong').all_text_contents()==['6','3','2','1']
    page.locator('#pairs').fill('<img src=x onerror=alert(1)> x'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#pairs').fill(''); page.locator('#run').click(); assert page.locator('#save').is_disabled()
    page.locator('#rate').select_option('30'); page.locator('#only').uncheck(); page.locator('#sample').click()
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    b.close()
print('Chromium: sample, filtering, JSON/TSV download, 59.94, stale result, HTML injection, empty input, 390px, no external requests/errors passed')
