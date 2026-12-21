from pathlib import Path
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#metrics').inner_text().count('4/5')==1
    assert '47%' in page.locator('#metrics').inner_text()
    page.locator('#apply').click(); assert '5/5' in page.locator('#metrics').inner_text()
    page.locator('#applyAll').click(); assert page.locator('#opacity').input_value()=='54'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(d.value.path().read_text()); assert data['passed']==5 and data['opacity']==54
    page.locator('#samples').fill('invalid'); assert page.locator('#result').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('#error').inner_text()
    page.locator('#samples').fill('<img src=x onerror=alert(1)>,#FFFFFF'); page.locator('#run').click(); assert page.locator('#rows img').count()==0
    page.locator('#reset').click(); page.locator('#fg').select_option('black'); page.locator('#target').select_option('7'); page.locator('#run').click(); page.locator('#applyAll').click(); assert '5/5' in page.locator('#metrics').inner_text()
    page.locator('#samples').fill('\n'.join(f'P{i},#AABBCC' for i in range(500))); page.locator('#run').click(); assert page.locator('#rows tr').count()==500
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not any(x.startswith(('http:','https:')) for x in requests)
    b.close(); print('Browser PASS: HTML injection, sample, both apply buttons, JSON, invalidation, invalid input, safe labels, black/7, 500 rows, mobile, no HTTP/page errors')
