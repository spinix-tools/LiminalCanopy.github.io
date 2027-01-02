from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.set_content(Path(__file__).with_name('index.html').read_text())
    assert page.locator('#rows tr').count()==5
    assert page.locator('#rows tr').first.inner_text().find('3、4')>=0
    assert page.locator('.unique').count()==3
    page.locator('#rows tr').nth(3).get_by_role('button').click()
    assert '対応させない' in page.locator('#detail').inner_text()
    with page.expect_download() as d: page.locator('#save').click()
    assert len(json.loads(Path(d.value.path()).read_text())['rows'])==5
    page.locator('#new').fill('A B C B D E F')
    assert page.locator('#results').is_hidden() and page.locator('#save').is_disabled()
    page.locator('#run').click();assert page.locator('.unique').count()==5
    page.locator('#notes').fill('99: bad');page.locator('#run').click()
    assert page.locator('#results').is_hidden() and '確認' in page.locator('#status').inner_text()
    page.locator('#sample').click();assert page.locator('#rows tr').count()==5
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not [u for u in requests if u.startswith(('http:','https:'))]
    browser.close()
print('Chromium: sample, detail, JSON download, invalidation, identical score, invalid input, reset, 390px, no JS errors or HTTP requests: PASS')
