from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert '両言語で時間予算内' in page.locator('#status').inner_text()
    assert page.locator('#output tbody tr').count()==7
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text()); print('sample',data['best'],data['selected'],data['full'])
    assert data['best']['j']<=180 and data['best']['e']<=180
    page.locator('#eb').fill('0'); assert page.locator('#export').is_disabled(); page.locator('#run').click(); assert '必読解説だけで予算超過' in page.locator('#status').inner_text()
    page.locator('#rows').fill('A||1|0|0'); page.locator('#run').click(); assert page.locator('#export').is_disabled(); assert '整数' in page.locator('#status').inner_text()
    page.locator('#sample').click(); assert not page.locator('#export').is_disabled()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close(); print('PASS: Chromium sample, JSON, mandatory infeasibility, invalidation, invalid data, reset, 390px, no JS errors or HTTP requests')
