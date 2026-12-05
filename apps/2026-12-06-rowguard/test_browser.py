from pathlib import Path
import csv
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    try:
        page.goto((root/'index.html').as_uri())
        assert page.locator('#result').is_visible()
        mode='file URL'
    except Exception:
        page.close();page=b.new_page(viewport={"width":1200,"height":1000},accept_downloads=True)
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("request",lambda r:requests.append(r.url) if r.url.startswith(("http:","https:")) else None)
        page.set_content((root/'index.html').read_text())
        mode='set_content'
    assert page.locator('#list input').count()==32
    assert page.locator('#list .event').count()==8
    assert '5、7、9、15、17、23、25、29' in page.locator('#events').inner_text()
    page.locator('#list input').first.check();assert '完了 1 / 32' in page.locator('#progress').inner_text()
    with page.expect_download() as d:page.locator('#download').click()
    with open(d.value.path()) as f: data=list(csv.DictReader(f))
    assert len(data)==32 and data[0]['completed']=='1' and data[-1]['stitches']=='76'
    assert sum(int(x['shaping']) for x in data)==8 and all(x['allowed']=='1' for x in data if x['shaping']=='1')
    page.locator('#clear').click();assert '完了 0 / 32' in page.locator('#progress').inner_text()
    page.locator('#target').fill('82');assert not page.locator('#result').is_visible();page.locator('button[type=submit]').click();assert '配置可能 10 回' in page.locator('#status').inner_text()
    page.locator('#target').fill('77');page.locator('button[type=submit]').click();assert '割り切れません' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#result').is_visible()
    page.locator('#target').fill('44');page.locator('button[type=submit]').click();assert '44 目' in page.locator('#metrics').inner_text()
    page.locator('#sample').click();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close();print('PASS:',mode,'sample, progress, CSV, invalidation, impossible/invalid, decrease, reset, 390px, 0 JS errors / 0 HTTP requests')
