from pathlib import Path
import json
from playwright.sync_api import sync_playwright
base=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1100},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((base/'index.html').read_text())
    assert '6/6' in page.locator('#result').inner_text()
    assert '40/40' in page.locator('#result').inner_text()
    page.screenshot(path=str(base/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text())
    assert report['plan']['count']==6 and report['serial']['count']==3 and report['serial']['points']==18
    assert len(report['plan']['schedule'])==4
    print('sample',report['plan']['points'],report['serial']['points'],[[t['id'] for t in g] for g in report['plan']['schedule']])
    page.locator('#slots').fill('2'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '未割当:' in page.locator('#result').inner_text()
    page.locator('#data').fill('A|<img src=x onerror=alert(1)>|R|1|1|2|-');page.locator('#run').click();assert page.locator('#result img').count()==0
    page.locator('#data').fill('broken');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.locator('#reset').click();assert '6/6' in page.locator('#result').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(base/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium HTML, sample, JSON export, invalidation, input validation, escaped text, reset, 390px, no HTTP or JS errors')
