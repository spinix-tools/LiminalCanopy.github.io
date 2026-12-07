from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.metric b').all_text_contents()==['5','6','1']
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as info: page.click('#save')
    data=json.loads(Path(info.value.path()).read_text())
    assert data['total']==5 and data['greedy']==6 and len(data['rows'])==4
    assert sum(x['left']+x['right'] for x in data['rows'])==5
    page.click('#impossible');assert '成立するペダル設定なし' in page.locator('#status').inner_text();assert page.locator('#save').is_disabled()
    page.fill('#score','C4');page.click('#run');assert '確認' in page.locator('#status').inner_text()
    page.fill('#score','C#');page.select_option('#start','free');page.click('#run');assert page.locator('.metric b').first.inner_text()=='0'
    page.fill('#score','C\nD');assert page.locator('#save').is_disabled() and page.locator('#result').inner_text()==''
    page.fill('#score','\n'.join(['C E G']*40));page.click('#run');assert page.locator('.step').count()==40
    page.select_option('#start','natural');page.click('#sample');page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium sample, JSON download, infeasible/invalid, free start, stale result, 40 rows, mobile width, no JS errors/HTTP requests')
