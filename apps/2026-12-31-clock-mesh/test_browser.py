from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#results').is_visible()
    print(page.locator('#devices').inner_text())
    print(page.locator('#metrics').inner_text())
    assert '0.000' in page.locator('#metrics').inner_text()
    with page.expect_download() as d:page.click('#save')
    result=json.loads(Path(d.value.path()).read_text())
    assert result['maps'][2]['direct']==0 and abs(result['maps'][2]['ppm']+200)<1e-6
    page.click('#noise');assert '設定値を超える' in page.locator('#note').inner_text()
    print('noisy:',page.locator('#metrics').inner_text())
    page.click('#weak');assert page.locator('#results').is_hidden() and '情報不足' in page.locator('#status').inner_text()
    page.click('#demo');page.fill('#ref','C');assert page.locator('#results').is_hidden();page.click('#run');assert page.locator('#results').is_visible()
    page.fill('#data','bad');page.click('#run');assert page.locator('#results').is_hidden()
    page.click('#demo');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    page.screenshot(path='/mnt/data/clock-mesh-preview.png',full_page=True)
    b.close()
    print('Chromium: demo, warning, rank/row rejection, ref switch, invalidation, JSON download, 390px layout, no page errors or HTTP requests passed')
