from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#message').inner_text()=='最少ヒントを証明しました'
    assert page.locator('#puzzle .given').count()==3
    assert page.locator('#puzzle .cell').count()==16
    assert '24' in page.locator('#metrics').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as d: page.locator('#save').click()
    report=json.loads(Path(d.value.path()).read_text()); assert report['solutions']==24 and len(report['hints'])==3
    page.locator('#policy').select_option('white'); assert page.locator('#result').is_hidden()
    page.locator('#run').click(); assert page.locator('#puzzle .given.black').count()==0
    page.locator('#mode').select_option('lock')
    for i in range(16): page.locator('#drawing button').nth(i).click()
    page.locator('#run').click(); assert '唯一解にできません' in page.locator('#message').inner_text(); assert page.locator('#result').is_hidden()
    page.locator('#sample').click(); page.locator('#mode').select_option('paint'); page.locator('#drawing button').first.click(); assert page.locator('#result').is_hidden()
    page.locator('#clear').click(); page.locator('#run').click(); assert page.locator('#puzzle .given').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    page.emulate_media(media='print'); assert page.locator('.editor').is_hidden() and page.locator('#result').is_visible() and page.locator('#alternate').is_hidden()
    assert not errors and not requests,(errors,requests)
    browser.close()
    print('Chromium: sample, export, policy, locks, editing, empty board, 390px overflow, print CSS; 0 JS errors / 0 HTTP requests')
