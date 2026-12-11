from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert page.locator('#rows tr').count()==4
    assert page.locator('#stats strong').all_text_contents()==['2','3','2','1']
    page.locator('#filter').select_option('new');assert page.locator('#rows tr').count()==2
    with page.expect_download() as dl:page.locator('#save').click()
    report=json.loads(Path(dl.value.path()).read_text());assert report['counts']['new']==2 and 'P4' not in json.dumps(report)
    page.locator('#b').fill('id,note,amount\nP1,ok,1\nP1,ok,2');assert page.locator('#result').is_hidden()
    page.locator('#run').click();assert '重複' in page.locator('#error').inner_text()
    page.locator('#sample').click();assert page.locator('#rows tr').count()==4
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS Chromium: sample, filter, JSON download, edit invalidation, invalid ID, reset, mobile width, 0 JS errors/HTTP requests')
