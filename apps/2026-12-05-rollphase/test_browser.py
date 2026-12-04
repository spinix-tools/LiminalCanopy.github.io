from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content((p/'index.html').read_text())
    assert page.locator('.metric strong').all_text_contents()==['1','0','1']
    page.screenshot(path=str(p/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text())
    assert data['best']['bought']==0 and data['base']['bought']==1
    page.locator('#stock').fill('')
    assert page.locator('#export').is_disabled()
    page.locator('#run').click()
    assert page.locator('.metric strong').all_text_contents()[1]=='2'
    page.locator('#drops').fill('250,64')
    page.locator('#run').click()
    assert page.locator('#error').inner_text() and page.locator('#export').is_disabled()
    page.locator('#reset').click()
    page.locator('#widths').fill('5')
    page.locator('#generate').click()
    assert len(page.locator('#drops').input_value().splitlines())==5
    page.locator('#run').click()
    assert page.locator('.metric strong').count()==3
    page.locator('#reset').click()
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(p/'mobile.png'),full_page=True)
    assert not errors,errors
    assert not [u for u in requests if u.startswith(('http:','https:'))],requests
    b.close()
print('PASS: Chromium sample, JSON download, invalidation, no stock, invalid input, generate, reset, 390px; 0 JS errors / HTTP(S) requests')
