from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1100,'height':850},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('https:','http:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '要確認 1 / 3' in page.locator('#status').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#suggest').click()
    assert '1 → 0組' in page.locator('#proposal').inner_text()
    page.locator('#apply').click()
    assert '要確認 0 / 3' in page.locator('#status').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['result']['flags']==0
    page.locator('#data').fill('bad');assert page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('#error').inner_text()
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network
    print('Chromium: sample, retiming, apply, JSON download, invalidation, invalid input, reset, 390px layout PASS; page errors=0; HTTP requests=0')
    b.close()
