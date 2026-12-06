from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1120,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content((root/'index.html').read_text())
    assert page.locator('#status').inner_text()=='指定条件を満たす配置'
    assert page.locator('#rows tr').count()==4
    page.screenshot(path=str(root/'desktop.png'),full_page=True)
    page.locator('#original').click(); assert page.locator('#pos').inner_text()=='300 mm'
    page.locator('#best').click(); assert page.locator('#pos').inner_text()!='300 mm'
    with page.expect_download() as info: page.locator('#save').click()
    data=json.loads(Path(info.value.path()).read_text()); assert data['best']['ok'] and data['selected']['s']==data['best']['s']
    page.locator('#close').fill('1000'); assert not page.locator('#results').is_visible()
    page.locator('button[type=submit]').click(); assert page.locator('#count').inner_text()=='0'
    page.locator('#length').fill('100'); page.locator('button[type=submit]').click(); assert page.locator('#error').inner_text() and not page.locator('#results').is_visible()
    page.locator('#reset').click(); assert page.locator('#status').inner_text()=='指定条件を満たす配置'
    page.locator('#slider').fill('0'); assert page.locator('#pos').inner_text()=='0 mm' and page.locator('#status').inner_text()=='指定条件を満たさない配置'
    page.locator('#best').click(); page.set_viewport_size({'width':390,'height':844}); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(root/'mobile.png'),full_page=True)
    assert not errors and not external,(errors,external)
    browser.close()
print('Chromium: direct HTML, sample, manual position, best, JSON download, stale invalidation, infeasible, invalid input, reset, mobile, no JS errors or HTTP(S) requests passed')
