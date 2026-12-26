from pathlib import Path
import json
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':390,'height':844},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((p/'index.html').read_text())
    assert page.locator('#cases tr').count()==10
    assert '2 / 4' in page.locator('#metrics').inner_text() and '2 / 6' in page.locator('#metrics').inner_text()
    page.get_by_role('button',name='詳細 A + D',exact=True).click()
    assert 'E + F' in page.locator('#plan').inner_text()
    assert '全テーマ目標に到達' in page.locator('#note').inner_text()
    with page.expect_download() as download: page.locator('#save').click()
    data=json.loads(Path(download.value.path()).read_text()); assert data['selected']['short']==0 and len(data['cases'])==10
    page.locator('#reserve').fill('E,不存在'); assert page.locator('#results').is_hidden()
    page.locator('#run').click(); assert '不正な資料' in page.locator('#error').inner_text()
    page.locator('#reset').click(); assert page.locator('#cases tr').count()==10
    page.locator('#reserve').fill('');page.locator('#run').click();assert '0 / 4' in page.locator('#metrics').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not requests,(errors,requests)
    browser.close()
print('PASS Chromium HTML injection: sample, scenario selection, JSON download, dirty state, invalid input, reset, empty reserve, 390px, no JS errors or external HTTP')
