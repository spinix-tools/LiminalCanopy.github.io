from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['4','2','9']
    assert page.locator('table tr').count()==5
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as info: page.locator('#save').click()
    report=json.loads(Path(info.value.path()).read_text());assert report['cap']==2 and len(report['plan'])==4
    page.locator('#jobs').fill('0,2,2,1,X\n0,2,2,1,X');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert '成立不能' in page.locator('#status').inner_text()
    page.locator('#jobs').fill('invalid');page.locator('#run').click();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();assert '最適解' in page.locator('#status').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close();print('PASS: sample, download, invalidation, infeasible, invalid input, reset, mobile 390px, no JS errors or HTTP requests')
