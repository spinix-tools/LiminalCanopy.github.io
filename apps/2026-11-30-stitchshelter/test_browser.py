from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1100,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '48目 → 42目' in page.locator('#recipe').inner_text()
    assert page.locator('.st.chosen').count()==12
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#strip button').nth(3).click()
    assert page.locator('#strip button').nth(3).get_attribute('aria-pressed')=='true'
    assert page.locator('#strip button').nth(3).get_attribute('class').find('protected')>=0
    page.locator('#target').fill('50')
    assert '48目 → 50目' in page.locator('#recipe').inner_text()
    page.locator('#steps input').first.check()
    with page.expect_download() as d: page.locator('#export').click()
    data=json.loads(d.value.path().read_text());assert data['target']==50 and data['possible']
    page.locator('#ranges').fill('1-48');assert '配置不能' in page.locator('#message').inner_text()
    page.locator('#ranges').fill('bad');assert page.locator('#export').is_disabled()
    page.locator('#sample').click();assert '48目 → 42目' in page.locator('#recipe').inner_text()
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors,errors;assert not requests,requests
    print('Chromium: sample, protection toggle, increase, checkbox, JSON download, impossible, invalid, reset, mobile width passed; 0 JS errors, 0 HTTP requests')
    browser.close()
