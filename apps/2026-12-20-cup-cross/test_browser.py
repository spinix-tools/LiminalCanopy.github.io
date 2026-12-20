from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
    try:
        page.goto((base/'index.html').as_uri()); mode='file URL'
    except Exception:
        page.close();page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
        page.set_content((base/'index.html').read_text()); mode='HTML insertion'
    assert page.locator('#output article').count()==4
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.select_option('#source','au');assert page.locator('#save').is_disabled()
    page.click('#run');assert page.locator('#output article').count()==1
    assert '-6.25%' in page.locator('#output').inner_text()
    page.select_option('#target','custom');assert page.locator('#cup').is_visible()
    page.fill('#cup','250');page.fill('#tbsp','20');page.click('#run')
    assert page.locator('#output tbody').last.inner_text().count('0%')>=8
    with page.expect_download() as info:page.click('#save')
    data=json.loads(Path(info.value.path()).read_text());assert data['scenarios'][0]['items'][1]['ml']==40
    page.fill('#recipe','x,1/0,cup');page.click('#run');assert page.locator('#error').inner_text() and page.locator('#save').is_disabled()
    page.click('#sample');assert page.locator('#output article').count()==4
    assert not errors and not requests,(errors,requests)
    print(f'Chromium PASS ({mode}): sample, invalidation, AU, custom, JSON download, invalid input, reset, 390px, no page errors / HTTP requests')
    browser.close()
