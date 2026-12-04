from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text(encoding='utf-8'))
    assert '適合 4 / 不適合 1 / 要確認 2' in page.locator('#summary').inner_text()
    assert page.locator('#rows tr').count()==7
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    page.locator('#filter').check(); assert page.locator('#rows tr').count()==3
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['rows'][1]['actual']==4
    page.locator('#expect').fill('date,route_id,min,max\n20261231,A,4,4');assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '適合 1 / 不適合 0 / 要確認 0' in page.locator('#summary').inner_text()
    page.locator('#expect').fill('date,route_id,min,max\n20260230,A,0,0');page.locator('#run').click(); assert '存在しない日付' in page.locator('#error').inner_text()
    page.locator('#sample').click()
    page.locator('input[type=file]').nth(3).set_input_files({'name':'expect.csv','mimeType':'text/csv','buffer':b'date,route_id,min,max\n20261231,A,4,4'})
    page.wait_for_function("document.getElementById('expect').value.endsWith('A,4,4')")
    page.locator('#run').click();assert '適合 1 / 不適合 0 / 要確認 0' in page.locator('#summary').inner_text()
    page.locator('#expect').fill('date,route_id,min,max\n20261231,<img src=x onerror=alert(1)>,0,0');page.locator('#run').click();assert page.locator('#rows img').count()==0;assert '未知路線' in page.locator('#rows').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: Chromium inline HTML, sample, filter, JSON download, input invalidation, invalid date, file import, literal HTML, 390px layout; 0 page errors / 0 external HTTP requests')
