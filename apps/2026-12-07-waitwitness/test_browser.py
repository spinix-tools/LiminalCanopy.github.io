from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1180,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if r.url.startswith(('http://','https://')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#rows tr').count()==2
    assert 'なし' in page.locator('#rows tr').first.inner_text()
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#rows tr').last.get_by_role('button').click()
    assert '全待ちのロンが不可' in page.locator('#explain').inner_text()
    assert '0' in page.locator('#wrows tr').first.inner_text()
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text())
    assert len(data['rows'])==2 and data['rows'][1]['blockers']==['1s']
    page.locator('#hand').fill('8z'); assert page.locator('#results').is_hidden()
    page.locator('#run').click(); assert '存在しない牌' in page.locator('#error').inner_text()
    page.locator('#sample').click(); assert page.locator('#results').is_visible()
    page.set_viewport_size({'width':390,'height':844}); page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium direct HTML, selection, JSON download, invalidation, invalid input, reset, mobile overflow: passed; 0 page errors / external HTTP requests')
