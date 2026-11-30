from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert '62100' not in page.locator('#metrics').inner_text()
    assert '62.10 KB' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.locator('#cap').fill('5')
    assert page.locator('#save').is_disabled()
    page.locator('#run').click()
    assert '55.35 KB' in page.locator('#metrics').inner_text()
    with page.expect_download() as dl: page.locator('#save').click()
    data=json.loads(Path(dl.value.path()).read_text());assert data['best']['average']==55350
    page.locator('#assets').fill('100,1\n100,2');page.locator('#run').click();assert '重複不可' in page.locator('#status').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#assets').fill('100,1');page.locator('#run').click();assert '成立する候補集合がありません' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    b.close()
print('Chromium inline: sample, edit invalidation, optimization, JSON download, invalid input, infeasible, mobile, no errors/HTTP passed')
