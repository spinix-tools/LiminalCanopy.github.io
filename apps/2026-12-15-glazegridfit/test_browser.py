from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, io
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.tile[aria-pressed=true]').count()==15
    assert page.locator('#result .stat strong').all_text_contents()==['15','10 mL','10 mL']
    assert page.locator('tbody tr').count()==15
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#none').click();assert page.locator('#csv').is_disabled();assert '試験点を1つ以上' in page.locator('#result').inner_text()
    page.locator('.tile').first.click();assert page.locator('#result .stat strong').all_text_contents()==['1','12 mL','95 mL']
    page.locator('#edges').click();assert page.locator('.tile[aria-pressed=true]').count()==12
    page.locator('#all').click();page.locator('#c').fill('5');assert page.locator('#csv').is_disabled()
    page.locator('#c').fill('60');page.locator('#target').fill('1');assert page.locator('#csv').is_disabled()
    page.locator('#target').fill('12');page.locator('#step').select_option('1');assert page.locator('#result .stat strong').all_text_contents()==['15','10.8 mL','10.8 mL']
    with page.expect_download() as event:page.locator('#csv').click()
    d=event.value;rows=list(csv.DictReader(io.StringIO(Path(d.path()).read_text())))
    assert len(rows)==15 and all(abs(sum(float(row[k]) for k in ['A_mL','B_mL','C_mL'])-10.8)<1e-9 for row in rows)
    page.locator('#a').fill('');assert page.locator('#csv').is_disabled();page.locator('#a').fill('100')
    page.locator('#n').select_option('10');assert page.locator('.tile[aria-pressed=true]').count()==66
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.locator('#n').select_option('4');page.locator('#step').select_option('5');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    browser.close()
print('PASS: Chromium UI, select/clear/edges, constraints, CSV download, 66 tiles, 390px viewport; no JS errors or external HTTP requests')
