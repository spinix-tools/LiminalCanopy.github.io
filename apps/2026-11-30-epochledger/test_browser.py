from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==6
    assert page.locator('#rows td[data-status]').evaluate_all('(a)=>a.map(x=>x.dataset.status)')==['same','raw','other','missing','invalid','unsupported']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.select_option('#filter','raw'); assert page.locator('#rows tr').count()==1
    with page.expect_download() as d: page.click('#json')
    report=json.loads(Path(d.value.path()).read_text()); assert len(report['rows'])==6 and report['rows'][1]['expected']=='39268'
    with page.expect_download() as d: page.click('#tsv')
    assert len(Path(d.value.path()).read_text().splitlines())==7
    page.fill('#pairs','<img src=x onerror=alert(1)>,0'); assert page.locator('#json').is_disabled()
    page.select_option('#filter','all');page.click('#run');assert page.locator('#rows td[data-status]').get_attribute('data-status')=='invalid'
    page.click('#clear');assert page.locator('#rows tr').count()==0 and page.locator('#tsv').is_disabled()
    page.click('#sample');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests
    print('Chromium: sample, filter, JSON/TSV, invalid input, stale output, clear, 390px, zero page errors and HTTP requests: PASS')
    browser.close()
