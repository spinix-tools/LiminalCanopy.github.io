from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '4/4' in page.locator('#out').inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    with page.expect_download() as ev: page.locator('#json').click()
    data=json.loads(Path(ev.value.path()).read_text());assert data['assigned']==4 and data['totalShiftDays']==8
    with page.expect_download() as ev: page.locator('#csv').click()
    assert 'B,2027-01-11,2027-01-12,2027-01-12,2027-01-12,1,1' in Path(ev.value.path()).read_text()
    page.locator('#slots').fill('2027-01-12,1,*');assert page.locator('#json').is_disabled();page.locator('#run').click();assert '1/4' in page.locator('#out').inner_text() and '枠競合' in page.locator('#out').inner_text()
    page.locator('#miss').fill('bad');page.locator('#run').click();assert page.locator('#error').inner_text() and page.locator('#csv').is_disabled()
    page.locator('#reset').click();assert '4/4' in page.locator('#out').inner_text()
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'mobile.png'),full_page=True);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests
    browser.close()
print('Chromium: inline HTML, sample, JSON/CSV downloads, partial plan, invalidation, invalid input, reset, mobile, no JS errors/HTTP requests: PASS')
