from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('.metric').all_text_contents()==['357°','5°']
    assert '未包含 1 点' in page.locator('#out').inner_text()
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert data['recommended']==[177,-20,-178,-16]
    page.locator('#src').fill('0,90'); assert page.locator('#save').is_disabled(); page.locator('#run').click(); assert '緯度' in page.locator('#status').inner_text()
    page.locator('#src').fill('{"type":"Point","coordinates":[180,3]}'); page.locator('#candidate').fill(''); page.locator('#run').click(); assert page.locator('.metric').all_text_contents()==['0°','0°']
    page.locator('#clear').click(); assert page.locator('#src').input_value()=='' and page.locator('#save').is_disabled()
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'); page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close(); print('Chromium inline HTML, download, invalidation, invalid input, GeoJSON, clear, 390px, no HTTP or JS errors: PASS')
