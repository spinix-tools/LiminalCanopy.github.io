from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('.stat strong').first.inner_text()=='2'
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#limit').fill('1'); assert page.locator('#save').is_disabled()
    page.locator('#run').click(); assert page.locator('.stat strong').first.inner_text()=='4'
    page.locator('#stock').fill('春,1'); page.locator('#run').click(); assert '未計数' in page.locator('#out').inner_text()
    page.locator('#sample').click(); assert page.locator('.stat strong').first.inner_text()=='2'
    with page.expect_download() as d: page.locator('#save').click()
    data=json.loads(Path(d.value.path()).read_text()); assert len(data['waves'])==2
    page.locator('#jobs').fill('<img src=x onerror=alert(1)>'); page.locator('#run').click(); assert page.locator('#out img').count()==0
    page.locator('#sample').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors; assert not requests,requests
    browser.close()
print('Chromium: sample, limit, invalidation, unknown stock, reset, JSON download, escaped text, mobile layout; no JS errors / external HTTP requests')
