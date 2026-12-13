from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1000,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#stats strong').all_text_contents()==['1','1','2']
    page.locator('#only').check();assert page.locator('.cell').count()==2
    page.locator('#only').uncheck();page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#mirror').click();assert '最小差 0点' in page.locator('#best').inner_text()
    page.locator('#view').select_option('1');assert page.locator('#stats strong').all_text_contents()==['0','0','0']
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['selected']==1 and data['candidates'][1]['dots']==0
    page.locator('#obs').fill('1');assert not page.locator('#result').is_visible();page.locator('#run').click();assert 'セル数が異なります' in page.locator('#status').inner_text()
    page.locator('#obs').fill('<script>');page.locator('#run').click();assert not page.locator('#result').is_visible()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    b.close()
print('PASS: Chromium UI, filter, mirror, JSON download, stale result, invalid/unequal input, 390px layout, no JS errors or HTTP requests')
