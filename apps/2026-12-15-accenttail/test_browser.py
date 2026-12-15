from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; network=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert [page.locator('#'+x).inner_text() for x in ('bare','resolved','remain')]==['1','1','0']
    assert page.locator('#groups .warn').count()==2
    page.locator('input[value=tail]').check()
    assert page.locator('#groups .warn').count()==0
    assert page.locator('#groups .tail').count()==5
    page.locator('#quiz button').first.click()
    assert '/1' in page.locator('#score').inner_text()
    page.locator('#next').click(); page.locator('#tone').click(); page.wait_for_timeout(1000)
    assert 'unavailable' not in page.locator('#score').inner_text().lower()
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text()); assert (data['bare'],data['resolved'],data['remain'])==(1,1,0)
    page.locator('#deck').fill('bad'); assert page.locator('#export').is_disabled()
    page.locator('#run').click(); assert 'Row 1' in page.locator('#status').inner_text()
    page.locator('#deck').fill('A|は し|0\nB|ハ シ|0'); page.locator('#run').click()
    assert page.locator('#remain').inner_text()=='1' and page.locator('#next').is_disabled()
    page.locator('#reset').click(); page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not network,(errors,network)
    browser.close()
    print('Chromium: direct HTML load, mode switch, quiz, tone invocation, JSON, invalidation, invalid input, ambiguous deck, 390px layout passed; 0 JS errors, 0 HTTP requests')
