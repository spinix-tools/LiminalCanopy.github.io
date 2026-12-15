from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, io
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1000,'height':950},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#deviation').inner_text()=='1.333 本'
    assert page.locator('.dent.fixed').count()==3
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#csv')
    rows=list(csv.DictReader(io.StringIO(Path(d.value.path()).read_text())))
    assert len(rows)==12 and sum(int(r['ends']) for r in rows)==20
    assert [r['ends'] for r in rows if r['fixed']=='1']==['3','0','3']
    page.fill('#total','34'); assert page.locator('#output').is_hidden()
    page.click('#run'); assert '6〜33' in page.locator('#error').inner_text()
    page.click('#sample'); assert page.locator('#output').is_visible()
    page.fill('#fixed','1:3 01:2');page.click('#run');assert '重複' in page.locator('#error').inner_text()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    print('Chromium: direct HTML, sample, CSV, invalidation, infeasibility, duplicate, reset, 390px, zero JS errors and HTTP requests: PASS')
    b.close()
