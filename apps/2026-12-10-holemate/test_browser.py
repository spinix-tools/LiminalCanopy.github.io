from pathlib import Path
import json, csv, io
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert 'すべて満たします' in page.locator('#status').inner_text()
    assert '25' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.click('#csv')
    data=list(csv.DictReader(io.StringIO(Path(d.value.path()).read_text())))
    assert len(data)==25 and data[-1]['A_mm']=='95.000000' and data[-1]['B_mm']=='97.000000'
    with page.expect_download() as d: page.click('#json')
    plan=json.loads(Path(d.value.path()).read_text());assert plan['holes']==25 and len(plan['positions'])==25
    page.fill('#segments','8,9,1');assert page.locator('#csv').is_disabled();page.click('#calc');assert '超える' in page.locator('#status').inner_text()
    page.fill('#segments','bad');page.click('#calc');assert page.locator('#json').is_disabled()
    page.click('#reset');assert 'すべて満たします' in page.locator('#status').inner_text()
    page.fill('#pitch','');page.click('#calc');assert page.locator('#csv').is_disabled()
    page.click('#reset');page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    print('Chromium HTML direct load: sample, CSV, JSON, stale result, fixed count, invalid input, reset, 390px, no page errors or external HTTP requests passed')
    browser.close()
