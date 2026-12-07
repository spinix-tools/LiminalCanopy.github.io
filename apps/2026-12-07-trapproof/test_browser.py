from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#results').is_visible()
    print('sample:',page.locator('#best').inner_text(),page.locator('#gap').inner_text(),page.locator('#added').inner_text())
    assert page.locator('#rows tr').count()==5
    page.select_option('#width','0'); page.select_option('#dx','2'); page.select_option('#dy','0')
    assert '境界白抜け 16' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.click('#export')
    result=json.loads(Path(d.value.path()).read_text()); assert len(result['rows'])==5 and len(result['rows'][0]['cases'])==25
    with page.expect_download() as d: page.click('#plate')
    assert Path(d.value.path()).read_text().splitlines()==page.locator('#b').input_value().splitlines()
    page.fill('#a','bad'); assert page.locator('#results').is_hidden(); page.click('#run'); assert page.locator('#error').inner_text()
    page.click('#sample'); assert page.locator('#results').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    page.set_viewport_size({'width':1100,'height':900});page.screenshot(path=str(p/'desktop.png'),full_page=True)
    page.fill('#a','\n'.join(['1'*32+'0'*32]*64));page.fill('#b','\n'.join(['0'*32+'1'*32]*64));page.fill('#d','5');page.fill('#r','5');page.click('#run');assert page.locator('#rows tr').count()==6
    assert not errors and not requests,(errors,requests)
    print('Chromium: sample, offset, JSON/text downloads, invalidation, 390px layout, max 64x64, zero page errors/HTTP requests passed.')
    b.close()
