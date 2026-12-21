from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    try:
        page.goto((root/'index.html').as_uri()); page.locator('#result').wait_for(state='visible',timeout=3000); method='file URL'
    except Exception:
        page.close(); page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
        page.set_content((root/'index.html').read_text()); method='set_content'
    assert '29日目' in page.locator('#summary').inner_text()
    assert '4 / 23日' in page.locator('#metrics').inner_text()
    page.select_option('#choice','0'); assert '追加 24 枠' in page.locator('#detail').inner_text()
    assert page.locator('.day.over').count()>0
    with page.expect_download() as d: page.click('#download')
    report=json.loads(Path(d.value.path()).read_text()); assert report['selected']['start']==10 and report['best']['start']==29
    page.fill('#deadline','50'); assert page.locator('#result').is_hidden(); page.click('#run'); assert 'ありません' in page.locator('#summary').inner_text(); assert '24枠' in page.locator('#metrics').inner_text()
    page.fill('#cap','50'); page.click('#run'); assert page.locator('#warning').is_visible()
    page.fill('#existing','<img src=x onerror=alert(1)>,2,2,1'); page.click('#run'); assert page.locator('#result').is_hidden(); assert '<img' in page.locator('#err').inner_text(); assert page.locator('#err img').count()==0
    page.click('#reset'); assert '29日目' in page.locator('#summary').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors, errors; assert not requests, requests
    browser.close(); print('Chromium:',method,'; sample, selection, overload, no feasible start, download, invalidation, literal input, reset, 390px, no JS errors/HTTP passed')
