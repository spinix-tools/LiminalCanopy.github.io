from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':1000},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.tile').count()==16
    assert page.locator('.metric strong').all_text_contents()==['16','12/15','連結']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#blind').click()
    assert not page.locator('#names').is_visible()
    assert not page.locator('.tile small').count()
    assert not page.locator('.key').count()
    page.locator('#blind').click()
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text()); assert data['covered']==12 and len(data['tiles'])==4
    page.locator('#capacity').fill('1'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert '不足' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('.tile').count()==16
    page.locator('#names').fill('<img src=x onerror=alert(1)>\nB'); page.locator('#run').click(); assert page.locator('.tile img').count()==0
    page.locator('#reset').click(); page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close()
    print('Chromium UI, blind mode, JSON download, invalidation, invalid input, safe text, mobile width: PASS; page errors=0, external HTTP=0')
