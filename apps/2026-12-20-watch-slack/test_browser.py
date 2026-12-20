from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert '最大配置数が 1 件減りました' in page.locator('#out').inner_text(),page.locator('#out').inner_text()
    assert page.locator('#out .summary').all_text_contents()==['6 / 6 作品 ・ 5,300','5 / 6 作品 ・ 4,400']
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    with page.expect_download() as d:
        page.locator('#export').click()
    data=json.loads(Path(d.value.path()).read_text());assert data['normal']['count']==6 and data['stress']['count']==5
    page.locator('#shock').fill('0');assert page.locator('#export').is_disabled();page.locator('#run').click();assert '同じ' in page.locator('#out').inner_text()
    page.locator('#budget').fill('-1');page.locator('#run').click();assert page.locator('#error').inner_text();assert page.locator('#export').is_disabled()
    page.locator('#sample').click();page.locator('#addW').click();assert page.locator('#works .work').count()==7
    page.locator('#works .work').last.get_by_role('button',name='削除').click();assert page.locator('#works .work').count()==6
    page.locator('#addS').click();assert page.locator('#services .service').count()==4
    assert not errors and not requests,(errors,requests)
    print('Chromium set_content: sample, JSON download, invalidation, validation, add/remove, 390px, no page errors or HTTP requests passed')
    browser.close()
