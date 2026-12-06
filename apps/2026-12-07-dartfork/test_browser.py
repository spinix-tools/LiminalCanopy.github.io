from pathlib import Path
from playwright.sync_api import sync_playwright
import json, os
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats').inner_text().find('22.03%')>=0
    assert page.locator('#ranking tr').count()==12
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#score').fill('40');assert page.locator('#results').is_hidden()
    page.locator('#darts').select_option('1');page.locator('#calc').click();assert '25.00%' in page.locator('#stats').inner_text()
    page.locator('#hit').select_option('D20');page.locator('#apply').click();assert 'FINISH' in page.locator('#terminal').inner_text();assert page.locator('#apply').is_disabled()
    with page.expect_download() as info:page.locator('#export').click()
    data=json.loads(Path(info.value.path()).read_text());assert data['history']==['D20'] and 'FINISH' in data['terminal']
    page.locator('#reset').click();page.locator('#hit').select_option('SB');page.locator('#apply').click();assert page.locator('#score').input_value()=='57' and page.locator('#darts').input_value()=='2'
    page.locator('#score').fill('20');page.locator('#calc').click();page.locator('#hit').select_option('S20');page.locator('#apply').click();assert 'BUST' in page.locator('#terminal').inner_text()
    page.locator('#p00').fill('');page.locator('#calc').click();assert page.locator('#results').is_hidden();assert '入力してください' in page.locator('#message').inner_text()
    page.locator('#reset').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close();print('PASS: direct HTML, ranking, finish/bust, next throw, invalidation, JSON download, mobile overflow; JS errors=0, external HTTP=0')
