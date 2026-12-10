from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[];requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats').inner_text().split()==['確認済み','/','対象','3','/','4','追加','3','削除＋重複','3','未確認・範囲外','1']
    assert page.locator('#rows tr').count()==7
    page.locator('#filter').select_option('unknown');assert page.locator('#rows tr').count()==1
    page.locator('#page').select_option('2');assert 'ja/help' in page.locator('#tags').input_value()
    with page.expect_download() as d: page.locator('#save').click()
    assert json.loads(Path(d.value.path()).read_text())['counts']=={'add':3,'remove':2,'duplicate':1,'unknown':1}
    page.locator('#observed').fill('');assert page.locator('#save').is_disabled();page.locator('#run').click();assert '照合完了' in page.locator('#status').inner_text()
    page.locator('#plan').fill('invalid');page.locator('#run').click();assert '入力エラー' in page.locator('#status').inner_text();assert page.locator('#save').is_disabled()
    page.locator('#sample').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS: HTML direct load, sample, filter, tag selection, JSON download, invalidation, invalid input, reset, 390px, zero page errors and HTTP requests')
