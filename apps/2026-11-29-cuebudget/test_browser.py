from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#result').is_visible()
    print('sample',page.locator('#before').inner_text(),page.locator('#after').inner_text(),page.locator('#over').inner_text(),page.locator('#verdict').inner_text())
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    for button in ['save','report']:
        with page.expect_download() as info:page.locator('#'+button).click()
        data=Path(info.value.path()).read_text()
        if button=='report': assert len(json.loads(data)['plan'])==3
        else: assert '朝の光が差し込む' in data and '-->' in data
    page.locator('#shift').fill('0');assert not page.locator('#result').is_visible();page.locator('#run').click();assert page.locator('#result').is_visible();assert '達成不能' in page.locator('#verdict').inner_text()
    page.locator('#cuts').fill('1000');page.locator('#run').click();assert not page.locator('#result').is_visible();assert '横断' in page.locator('#status').inner_text()
    page.locator('#sample').click();page.locator('#source').fill('1\n00:00:00,500 --> 00:00:02,000\n<img src=x onerror=alert(1)>');page.locator('#run').click();assert page.locator('#rows img').count()==0
    page.locator('#sample').click();page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not requests,(errors,requests)
    browser.close();print('browser: sample, SRT/JSON downloads, invalidation, infeasible target, cut rejection, text safety, mobile PASS; errors=0 HTTP=0')
